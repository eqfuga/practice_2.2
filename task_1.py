import requests

urls = [
    "https://github.com/",
    "https://www.binance.com/en",
    "https://tomtit.tomsk.ru/",
    "https://jsonplaceholder.typecode.com/",
    "https://moodle.tomtit-tomsk.ru/"
]

for url in urls:
    try:
        response = requests.get(url)
        
        code = response.status_code
        
        if code == 200:
            status = "доступен"
        elif code == 403:
            status = "вход запрещен"
        elif code == 404:
            status = "не найден"
        else:
            status = "не доступен"
            
        print(url, "–", status, "–", code)
        
    except:
        print(url, "–", "не доступен", "–", "ошибка")