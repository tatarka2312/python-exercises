# 2026-11-24 - Задача 61: `load_expense(path)` ✅

import json


def load_expense(path):
    with open(path, "r", encoding="utf-8") as file:
        book = json.load(file)
    return book


result = load_expense("expense.json")

print(f"Item: {result['item']}")
print(f"Price: {result['price']}")
