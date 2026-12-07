# url = input('address: ')
url = 'http://www.naver.com/edit/page/7022'

print(f"address: {url}")

FQDN = url.split('/')[2]
FQDN_LAST = FQDN.split('.')[2]

print(f"domain: {FQDN_LAST}")