# 2026-11-23 - Задача 59: `expense_to_json(expense)` ✅

import json

book = {"item": "tea", "price": 4}


def expense_to_json(expense):
    text = json.dumps(expense)
    return text


text = expense_to_json(book)
print(text)
print(type(text))
