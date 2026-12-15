# 2026-11-11 - Задача 45 ✅ (19:59, версия 2, циклом)

items = ["bread", "milk", "cheese"]
with open("shopping.txt", "w", encoding="utf-8") as f:
    for i in items:
        f.write(f"{i}\n")


with open("shopping.txt", encoding="utf-8") as f:
    text = f.read().splitlines()

count = 1
for i in text:
    print(f"{count}. {i}")
    count += 1
