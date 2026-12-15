# 2026-10-31 - Задача 11 — угадай число (решена)

import random

secret = random.randint(1, 100)
total = 1
a = int(input("Введите ваше число "))
while a != secret:
    total += 1
    if secret > a:
        print("Больше")
    else:
        print("Меньше")
    a = int(input("Введите ваше число "))
print(f"Угадал! Попыток: {total}")
