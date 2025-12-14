import json
import csv

country = {
    "Название": "Италия",
    "Столица": "Рим",
    "Население": 2748109
}

with open("country.json", "w", encoding="utf-8") as file:
    json.dump(country, file, ensure_ascii=False, indent=4)

print("Файл country.json создан")

with open("country.json", "r", encoding="utf-8") as file:
    country = json.load(file)

country["Язык"] = "Итальянский"

with open("country.json", "w", encoding="utf-8") as file:
    json.dump(country, file, ensure_ascii=False, indent=4)

print("Файл country.json обновлён")

employees = [
    {"Имя": "Иван", "Возраст": "30", "Город": "Москва", "Должность": "Разработчик"},
    {"Имя": "Мария", "Возраст": "28", "Город": "Санкт-Петербург", "Должность": "Менеджер"},
    {"Имя": "Алексей", "Возраст": "25", "Город": "Москва", "Должность": "Дизайнер"}
]

for employee in employees:
    if employee["Должность"] == "Разработчик":
        employee["Зарплата"] = 120000
    elif employee["Должность"] == "Менеджер":
        employee["Зарплата"] = 100000
    elif employee["Должность"] == "Дизайнер":
        employee["Зарплата"] = 90000

with open("employees_with_salary.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["Имя", "Возраст", "Город", "Должность", "Зарплата"])
    writer.writeheader()
    writer.writerows(employees)

print("Файл employees_with_salary.csv создан")

employees_data = []
with open("employees_with_salary.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    for row in reader:
        row["Возраст"] = int(row["Возраст"])
        row["Зарплата"] = int(row["Зарплата"])
        employees_data.append(row)

age_by_city = {}
count_by_city = {}
for employee in employees_data:
    city = employee["Город"]
    age_by_city[city] = age_by_city.get(city, 0) + employee["Возраст"]
    count_by_city[city] = count_by_city.get(city, 0) + 1

avg_age_by_city = {city: round(age_by_city[city]/count_by_city[city]) for city in age_by_city}

salary_by_position = {}
for employee in employees_data:
    pos = employee["Должность"]
    salary_by_position[pos] = salary_by_position.get(pos, 0) + employee["Зарплата"]

stats = {
    "средний_возраст_по_городам": avg_age_by_city,
    "сумма_зарплат_по_должностям": salary_by_position,
    "количество_по_городам": count_by_city
}

with open("stats.json", "w", encoding="utf-8") as file:
    json.dump(stats, file, ensure_ascii=False, indent=4)

print("Файл stats.json создан")