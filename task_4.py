import requests

url = "https://api.github.com"

while True:
    print("\n1.Профиль 2.Репозитории 3.Поиск 0.Выход")
    c = input("> ")
    
    if c == '1':
        user = input("Логин: ")
        r = requests.get(f"{url}/users/{user}").json()
        if 'login' in r:
            print(f"Имя: {r.get('name','Нет')}")
            print(f"Ссылка: {r['html_url']}")
            print(f"Репозиториев: {r['public_repos']}")
            print(f"Подписчиков: {r['followers']}")
            print(f"Подписок: {r['following']}")
        else:
            print("Не найден")
    
    elif c == '2':
        user = input("Логин: ")
        r = requests.get(f"{url}/users/{user}/repos").json()
        if isinstance(r, list):
            for repo in r[:5]:
                print(f"\n{repo['name']}")
                print(f"Ссылка: {repo['html_url']}")
                print(f"Язык: {repo.get('language','Не указан')}")
                print(f"Тип: {'Приватный' if repo['private'] else 'Публичный'}")
        else:
            print("Ошибка")
    
    elif c == '3':
        q = input("Поиск: ")
        r = requests.get(f"{url}/search/repositories", params={"q": q}).json()
        for item in r.get('items', [])[:5]:
            print(f"\n{item['full_name']}")
            print(f"Ссылка: {item['html_url']}")
            print(f"Язык: {item.get('language','Не указан')}")
    
    elif c == '0':
        break