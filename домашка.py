import json
from datetime import datetime

filename = "agents.json"

try:
    with open(filename, "r", encoding="utf-8") as file:
        agents = json.load(file)
except FileNotFoundError:
    print("Файл agents.json не знайдено. Створюємо порожній список.")
    agents = []
finally:
    print("Перевірку архіву завершено.")

name = input("Введіть ім'я агента: ")
codename = input("Введіть кодове ім'я агента: ")

while True:
    try:
        level = int(input("Введіть рівень агента: "))
        break
    except ValueError:
        print("Помилка: введіть ціле число.")

registered = datetime.now().strftime("%d.%m.%Y %H:%M")

agent = {
    "name": name,
    "codename": codename,
    "level": level,
    "registered": registered,
}

agents.append(agent)

with open(filename, "w", encoding="utf-8") as file:
    json.dump(agents, file, ensure_ascii=False, indent=4)

print("\nАгенти в архіві:")
for a in agents:
    print(f"{a['name']} ({a['codename']}), рівень {a['level']} — {a['registered']}")