# 2026-11-05 - Разминка: `sum_digits(number)` по памяти

number = input("Введите число: ")


def sum_digits(numbers):
    summa = 0
    for i in number:
        summa += int(i)
    return summa


print(sum_digits(number))
