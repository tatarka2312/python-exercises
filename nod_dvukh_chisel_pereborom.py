# 2026-11-02 - Задача 13 — НОД двух чисел перебором ✅

a = int(input("Введите первое число: "))
b = int(input("Введите второе число: "))
m = 0
if a < b:
    c = a
else:
    c = b

for i in range(1, c + 1):
    if a % i == 0 and b % i == 0:
        max = i
print(max)
