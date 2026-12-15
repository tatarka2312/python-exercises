# 2026-11-02 - Задача 12 — простое ли число ✅

n = int(input("Введите ваше числа: "))
flag = True
for i in range(2, n - 1):
    if n % i == 0:
        flag = False
        break
if flag == True:
    print("Простое")
else:
    print("Составное")
