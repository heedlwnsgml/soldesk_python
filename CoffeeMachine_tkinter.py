"""Search and delete matching visits in a dedicated Chrome profile."""

import argparse
from pathlib import Path
import re
import sys
from urllib.parse import urlencode, urlsplit

# 삭제할 도메인을 아래에 입력하세요. 항목은 쉼표로 구분하세요.
SITES = [
    "naver.com",
]

APP_DIR = Path(__file__).resolve().parent
HISTORY_URL = "chrome://history/"

# The list holds rows that Chrome has loaded, including rows outside the viewport.
HISTORY_LIST = """
const app = document.querySelector('history-app');
const list = app?.shadowRoot?.querySelector('history-list#history');
"""

READ_RESULTS = HISTORY_LIST + """
const info = app?.queryResult_?.info;
if (!list || !info || info.term !== arguments[0] ||
    list.queryState?.querying !== false || !Array.isArray(list.historyData_)) {
    return null;
}
return {
    urls: list.historyData_.map(entry => entry.url),
    finished: info.finished === true
};
"""

LOAD_MORE = HISTORY_LIST + """
list.dispatchEvent(new CustomEvent('query-history', {
    bubbles: true, composed: true, detail: true
}));
"""

SELECT_AND_PROMPT = HISTORY_LIST + """
const [snapshot, indices] = arguments;
const rows = list.historyData_;
if (list.queryState.querying || list.pendingDelete ||
    rows.length !== snapshot.length ||
    rows.some((entry, index) => entry.url !== snapshot[index])) {
    throw new Error('History changed before selection.');
}
list.unselectAllItems();
if (indices.length === rows.length) {
    list.selectAllItems();
} else if (typeof list.changeSelections_ === 'function') {
    list.changeSelections_(indices, true);
} else {
    for (const index of indices) list.changeSelection_(index, true);
}
if (list.getSelectedItemCount() !== indices.length) {
    throw new Error('Chrome did not select the expected number of rows.');
}
list.deleteSelectedWithPrompt();
"""

CONFIRM_BUTTON = HISTORY_LIST + """
const dialog = list?.shadowRoot?.querySelector('cr-dialog');
return dialog?.open ? dialog.querySelector('.action-button') : null;
"""

DELETE_FINISHED = HISTORY_LIST + """
return list && !list.pendingDelete && list.getSelectedItemCount() === 0;
"""


def read_domains(path, sites=None):
    if sites is None:
        try:
            sites = path.read_text(encoding="utf-8-sig").splitlines()
        except FileNotFoundError:
            raise ValueError(
                f"코드 상단의 SITES에 도메인을 입력하거나 {path} 파일을 만드세요."
            ) from None
    domains = []
    for line in sites:
        domain = line.strip().lower().rstrip(".")
        if not domain or domain.startswith("#"):
            continue
        domain = domain.encode("idna").decode("ascii")
        label = r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
        if len(domain) > 253 or not re.fullmatch(rf"{label}(?:\.{label})+", domain):
            raise ValueError(f"도메인 형식이 올바르지 않습니다. {line}")
        if domain not in domains:
            domains.append(domain)
    if not domains:
        raise ValueError(f"코드 상단의 SITES 또는 {path.name}에 삭제할 도메인을 입력하세요.")
    return domains


def matches_domain(url, domain):
    try:
        parsed = urlsplit(url)
        host = (parsed.hostname or "").rstrip(".")
        return parsed.scheme in {"http", "https"} and (
            host == domain or host.endswith("." + domain)
        )
    except ValueError:
        return False


def search_history(driver, wait, domain):
    driver.get(HISTORY_URL + "?" + urlencode({"q": domain}))
    result = wait.until(lambda browser: browser.execute_script(READ_RESULTS, domain))
    while not result["finished"]:
        count = len(result["urls"])
        driver.execute_script(LOAD_MORE)

        def next_page(browser):
            page = browser.execute_script(READ_RESULTS, domain)
            return page if page and (page["finished"] or len(page["urls"]) > count) else None

        result = wait.until(next_page, message=f"{domain} 검색 결과의 다음 페이지를 불러오지 못했습니다.")
    return result["urls"]


def clean_history(driver, wait, domains):
    total_removed = 0
    for domain in domains:
        previous_matches = None
        removed = 0
        while True:
            urls = search_history(driver, wait, domain)
            indices = [index for index, url in enumerate(urls) if matches_domain(url, domain)]
            if not indices:
                print(f"{domain} — 삭제 항목 {removed}개, 남은 일치 항목 없음")
                break
            matches = [urls[index] for index in indices]
            if matches == previous_matches:
                raise RuntimeError(f"{domain} 삭제 후 동일한 검색 결과가 남아 있습니다.")
            previous_matches = matches
            driver.execute_script(SELECT_AND_PROMPT, urls, indices)
            button = wait.until(
                lambda browser: browser.execute_script(CONFIRM_BUTTON),
                message="Chrome의 삭제 확인 창이 열리지 않았습니다.",
            )
            button.click()
            wait.until(
                lambda browser: browser.execute_script(DELETE_FINISHED),
                message="Chrome에서 삭제 완료를 확인하지 못했습니다.",
            )
            removed += len(indices)
        total_removed += removed
    return total_removed


def main():
    parser = argparse.ArgumentParser(description="설정한 사이트의 Chrome 방문 기록 삭제")
    parser.add_argument("--site", action="append", metavar="DOMAIN",
                        help="삭제할 도메인. 여러 사이트는 --site를 반복해서 지정합니다.")
    parser.add_argument("--profile", type=Path, default=APP_DIR / "chrome-profile",
                        help="Chrome 사용자 데이터 폴더 (기본값은 스크립트 옆 chrome-profile)")
    parser.add_argument("--open-profile", action="store_true",
                        help="같은 프로필을 열어 직접 방문 기록을 만들거나 확인합니다.")
    args = parser.parse_args()

    try:
        configured_sites = args.site if args.site is not None else (SITES or None)
        domains = [] if args.open_profile else read_domains(APP_DIR / "sites.txt", configured_sites)
        from selenium import webdriver
        from selenium.webdriver.support.ui import WebDriverWait

        profile_path = args.profile.resolve()
        print(f"Chrome 사용자 데이터 폴더 — {profile_path}", flush=True)
        options = webdriver.ChromeOptions()
        options.add_argument(f"--user-data-dir={profile_path}")
        options.add_argument("--no-first-run")
        options.add_experimental_option("detach", True)
        driver = webdriver.Chrome(options=options)
        if args.open_profile:
            driver.get(HISTORY_URL)
            print("같은 프로필로 다시 실행하기 전에 Chrome 창을 직접 닫으세요.")
        else:
            total_removed = clean_history(driver, WebDriverWait(driver, 20), domains)
            print(f"방문 기록 정리를 완료했습니다. 총 {total_removed}개 삭제했습니다.")
            if total_removed == 0:
                print("이 Chrome 프로필에 일치하는 기록이 없습니다. "
                      "--open-profile로 같은 프로필의 방문 기록을 확인할 수 있습니다.")
    except ImportError:
        print("Selenium이 필요합니다. python -m pip install selenium", file=sys.stderr)
        return 1
    except Exception as error:
        print(f"중단됨 — {str(error).splitlines()[0] if str(error) else type(error).__name__}",
              file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
