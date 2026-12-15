# 2026-11-24 - Разминка: `read_price(expense)` ✅

import json

text = '{"item": "apple", "price": 2}'


def read_price(expense):
    text = json.loads(expense)
    return text["price"]


text = read_price(text)
print(text)
