# 2026-10-30 - Задача 7 — сумма от 1 до N (решена)

a = int(input("Введите число "))
total = 0
for i in range(1, a + 1):
    total = total + i
print(total)
