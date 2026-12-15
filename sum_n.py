# 2026-11-04 - Задача 21: сумма цифр числа

n = str(input("Введите ваше число: "))


def sum_n(n):
    summa = 0
    for i in n:
        summa = summa + int(i)
    return summa


print(sum_n(n))
