# 2026-11-23 - Задача 58: `read_expense(text)` ✅

import json

text = '{"item": "bread", "price": 3}'


def read_expense(text):
    expense = json.loads(text)
    return expense


result = read_expense(text)
print(f"Item: {result['item']}")
print(f"Price: {result['price']}")
