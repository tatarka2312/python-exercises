# 2026-11-24 - Задача 60: `save_expense(expense, path)` ✅

import json

expense = {"item": "apple", "price": 2}


def save_expense(expense, path):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(expense, file)


save_expense(expense, "expense.json")
