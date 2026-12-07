import tkinter as tk
from decimal import Decimal, DecimalException
from tkinter import messagebox, simpledialog

PRICE = Decimal("300")
ADMIN_CODE = "soldesk1."

BODY = "#26333c"
PANEL = "#354651"
GOLD = "#f7bc65"

stock = 5
balance = Decimal("0")
machine_cash = Decimal("100000")

root = tk.Tk()
root.title("CoffeeMachine · 커피 자판기")
root.configure(bg=BODY)
root.resizable(False, False)

display = tk.StringVar(value="0원")
product = tk.StringVar()
status = tk.StringVar(value="돈을 넣고 구매 버튼을 누르세요.")
tray = tk.StringVar(value="▼ 상품 배출구")
quantity = tk.StringVar(value="1")


def won(amount):
    # 화면에 표시할 때만 원 단위로 반올림합니다.
    return f"{amount:,.0f}원"


def refresh():
    display.set(won(balance))
    product.set(f"따뜻한 커피 · 한 잔 {won(PRICE)} · 재고 {stock}잔")
    buy_button.config(state=tk.NORMAL if stock else tk.DISABLED)
    quantity_box.config(to=max(1, stock))


def read_amount(text):
    try:
        amount = Decimal(text.strip())
    except DecimalException:
        raise ValueError("금액을 숫자로 입력하세요.") from None

    if not amount.is_finite() or amount <= 0:
        raise ValueError("0보다 큰 금액을 입력하세요.")

    return amount


def insert_coin(amount):
    global balance

    balance += amount
    status.set(f"{won(amount)}을 투입했습니다.")
    refresh()


def deposit():
    text = amount_entry.get().strip()

    if text == ADMIN_CODE:
        amount_entry.delete(0, tk.END)
        open_admin()
        return

    try:
        insert_coin(read_amount(text))
    except ValueError as error:
        status.set(str(error))
        return
    except DecimalException:
        status.set("처리할 수 없는 금액입니다.")
        return

    amount_entry.delete(0, tk.END)


def buy():
    global stock, balance, machine_cash

    try:
        cups = int(quantity.get())
    except ValueError:
        status.set("수량을 정수로 입력하세요.")
        return

    if not 1 <= cups <= stock:
        status.set(f"구매 가능한 수량은 1~{stock}잔입니다.")
        return

    total = PRICE * cups
    if balance < total:
        status.set(f"{won(total - balance)}을 더 투입하세요.")
        return

    try:
        new_balance = balance - total
        new_cash = machine_cash + total
    except DecimalException:
        status.set("구매 금액을 처리할 수 없습니다.")
        return

    balance = new_balance
    machine_cash = new_cash
    stock -= cups

    tray.set(f"▼ 상품 배출구 · 커피 {cups}잔")
    status.set("커피가 나왔습니다.")
    quantity.set("1")
    refresh()


def refund():
    global balance

    returned = balance
    balance = Decimal("0")
    refresh()
    status.set(
        f"{won(returned)}을 반환했습니다."
        if returned
        else "반환할 잔액이 없습니다."
    )
    return returned


def close():
    returned = refund()
    if returned:
        messagebox.showinfo(
            "종료", f"남은 {won(returned)}을 반환했습니다.", parent=root
        )
    root.destroy()


def open_admin():
    window = tk.Toplevel(root)
    window.title("관리자 모드")
    window.transient(root)
    window.grab_set()
    account = tk.StringVar(master=window)

    def update_account():
        account.set(f"재고 {stock}잔 · 자판기 보유금 {won(machine_cash)}")
        refresh()

    def restock():
        global stock

        cups = simpledialog.askinteger(
            "재고 보충", "보충할 수량(잔)", minvalue=1, parent=window
        )
        if cups is not None:
            stock += cups
            update_account()

    def manage_cash(withdraw=False):
        global machine_cash

        action = "출금" if withdraw else "충전"
        text = simpledialog.askstring(action, f"{action}할 금액(원)", parent=window)
        if text is None:
            return

        try:
            amount = read_amount(text)
            if withdraw and amount > machine_cash:
                raise ValueError("자판기 보유금을 초과했습니다.")

            if withdraw:
                machine_cash -= amount
            else:
                machine_cash += amount
        except ValueError as error:
            messagebox.showerror("금액 오류", str(error), parent=window)
            return
        except DecimalException:
            messagebox.showerror("금액 오류", "처리할 수 없는 금액입니다.", parent=window)
            return

        update_account()

    tk.Label(window, textvariable=account, padx=20, pady=14).pack()

    for name, command in (
        ("재고 보충", restock),
        ("보유금 충전", manage_cash),
        ("보유금 출금", lambda: manage_cash(withdraw=True)),
        ("고객 모드로 돌아가기", window.destroy),
    ):
        tk.Button(window, text=name, command=command).pack(fill="x", padx=20, pady=4)

    update_account()


body = tk.Frame(root, bg=BODY, padx=24, pady=20)
body.pack(fill="both", expand=True)

tk.Label(
    body, text="COFFEE", font=("Sans", 28, "bold"), bg=BODY, fg="#f6f2e8"
).pack(anchor="w")

screen = tk.Frame(body, bg="#122322", padx=14, pady=10)
screen.pack(fill="x", pady=10)
tk.Label(screen, text="투입 잔액", bg="#122322", fg="#a8c8b9").pack(anchor="w")
tk.Label(
    screen, textvariable=display, font=("Monospace", 24, "bold"),
    bg="#122322", fg="#9df6ba"
).pack(anchor="w")
tk.Label(
    screen, textvariable=status, bg="#122322", fg="#d0e6d9",
    width=37, wraplength=315, anchor="w", justify="left"
).pack(fill="x")

selection = tk.Frame(body, bg=PANEL, padx=10, pady=10)
selection.pack(fill="x", pady=(0, 8))
tk.Label(selection, textvariable=product, bg=PANEL, fg="white").pack(anchor="w")
quantity_box = tk.Spinbox(selection, from_=1, to=stock, textvariable=quantity, width=4)
quantity_box.pack(side="left")
buy_button = tk.Button(selection, text="구매", command=buy, bg=GOLD)
buy_button.pack(side="left", padx=8)

coins = tk.LabelFrame(body, text="동전 투입구", bg=PANEL, fg="white", padx=8, pady=8)
coins.pack(fill="x")

for column, value in enumerate((10, 50, 100, 500, 1000)):
    coins.columnconfigure(column, weight=1)
    tk.Button(
        coins, text=won(value), command=lambda amount=value: insert_coin(Decimal(amount))
    ).grid(row=0, column=column, sticky="ew", padx=2)

tk.Label(coins, text="투입 금액 직접 입력", bg=PANEL, fg="white").grid(
    row=1, column=0, columnspan=5, sticky="w", pady=(8, 2)
)
amount_entry = tk.Entry(coins, show="")
amount_entry.grid(row=2, column=0, columnspan=4, sticky="ew", padx=2)
amount_entry.bind("<Return>", lambda event: deposit())
tk.Button(coins, text="투입", command=deposit, bg=GOLD).grid(
    row=2, column=4, sticky="ew", padx=2
)

tk.Label(
    body, textvariable=tray, bg="#151e25", fg="#f4dba7",
    font=("Sans", 13, "bold"), pady=14
).pack(fill="x", pady=10)

controls = tk.Frame(body, bg=BODY)
controls.pack(fill="x")
tk.Button(controls, text="잔액 반환", command=refund).pack(side="left")
tk.Button(controls, text="종료", command=close).pack(side="right")

root.protocol("WM_DELETE_WINDOW", close)
refresh()
root.mainloop()