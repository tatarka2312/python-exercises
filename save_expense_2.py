# 2026-11-24 - Задача 62 — сохранение и загрузка ✅

import json

expense = {"item": "milk", "price": 3}


def save_expense(path, expense):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(expense, file)


save_expense("expense.json", expense)


def load_expense(path):
    with open(path, "r", encoding="utf-8") as file:
        result = json.load(file)
    return result


result = load_expense("expense.json")
print(f"Item: {result['item']}")
print(f"Price: {result['price']}")
