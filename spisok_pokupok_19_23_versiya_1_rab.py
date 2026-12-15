# 2026-11-11 - Задача 45: список покупок (19:23, версия 1, работает)

items = ["bread", "milk", "cheese"]
with open("shopping.txt", "w", encoding="utf-8") as f:
    f.write(f"1. {items[0]}\n")
    f.write(f"2. {items[1]}\n")
    f.write(f"3. {items[2]}\n")


with open("shopping.txt", encoding="utf-8") as f:
    text = f.read()

print(text)
