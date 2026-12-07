import requests

def main():
    url = "https://jsonplaceholder.typicode.com/users"
    data = {"name": "Alice", "email": "alice@example.com"}
    resp = requests.post(url, json=data)

    print(resp.text)
    print('-' * 20)
    print(resp.json())
    print('-' * 20)
    print(resp.status_code)

if __name__ == '__main__':
    main()
