# 2026-11-04 - Задача 22: сколько раз цифра встречается в числе

number = input("Введите число в котором будем искать ")
digit = input("Введите, что будем искать ")


def count_digit(number, digit):
    result = number.count(digit)
    return result


print(f"Всего: {count_digit(number, digit)}")
