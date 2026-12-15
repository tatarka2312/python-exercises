# 2026-11-05 - Задача 24: сумма чётных цифр числа

numbers = input("Введите число: ")


def sum_even_digits(numbers):
    summa = 0
    for i in numbers:
        if int(i) % 2 == 0:
            summa += int(i)
    return summa


print(sum_even_digits(numbers))
