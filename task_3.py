import requests
import json
import os

SAVE_FILE = "save.json"

def load_groups():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}
    return {}

def save_groups(groups):
    with open(SAVE_FILE, 'w', encoding='utf-8') as f:
        json.dump(groups, f)

def get_currencies():
    try:
        response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
        return response.json()['Valute']
    except:
        print("Ошибка получения данных!")
        return None

groups = load_groups()

while True:
    print("\nМониторинг валют")
    print("1. Все валюты")
    print("2. Найти валюту по коду")
    print("3. Создать группу")
    print("4. Мои группы")
    print("5. Добавить валюту в группу")
    print("6. Удалить валюту из группы")
    print("0. Выход")
    
    choice = input("Выберите: ")
    
    if choice == '1':
        data = get_currencies()
        if data:
            for code, val in data.items():
                print(f"{code} - {val['Name']}: {val['Value']} руб.")
    
    elif choice == '2':
        data = get_currencies()
        if data:
            code = input("Введите код валюты: ").upper()
            if code in data:
                val = data[code]
                print(f"{code} - {val['Name']}: {val['Value']} руб.")
            else:
                print("Не найдено")
    
    elif choice == '3':
        name = input("Название группы: ")
        if name:
            groups[name] = []
            save_groups(groups)
            print("Группа создана")
    
    elif choice == '4':
        if groups:
            for g_name, g_list in groups.items():
                print(f"\n{g_name}: {g_list}")
        else:
            print("Нет групп")
    
    elif choice == '5':
        if not groups:
            print("Сначала создайте группу")
            continue
            
        print("Группы:", list(groups.keys()))
        g_name = input("Введите название группы: ")
        
        if g_name in groups:
            data = get_currencies()
            if data:
                code = input("Код валюты: ").upper()
                if code in data:
                    groups[g_name].append(code)
                    save_groups(groups)
                    print("Добавлено")
                else:
                    print("Нет такой валюты")
        else:
            print("Нет такой группы")
    
    elif choice == '6':
        if not groups:
            print("Нет групп")
            continue
            
        print("Группы:", list(groups.keys()))
        g_name = input("Введите название группы: ")
        
        if g_name in groups and groups[g_name]:
            print(f"Валюты: {groups[g_name]}")
            code = input("Код валюты для удаления: ").upper()
            if code in groups[g_name]:
                groups[g_name].remove(code)
                save_groups(groups)
                print("Удалено")
            else:
                print("Нет такой валюты в группе")
        else:
            print("Группа пустая или не существует")
    
    elif choice == '0':
        print("Пока")
        break