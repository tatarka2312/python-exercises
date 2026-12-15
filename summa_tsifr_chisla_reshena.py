# 2026-10-31 - Задача 9 — сумма цифр числа (решена)

a = int(input("Введите число "))
total = 0
while a > 0:
    total += a % 10
    a = a // 10
print(total)
