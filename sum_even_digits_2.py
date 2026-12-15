# 2026-11-08 - Разминка: `sum_even_digits(number)` по памяти ✅

number = input("Введите ваше число: ")


def sum_even_digits(number):
    total = 0
    for i in number:
        if int(i) % 2 == 0:
            total += int(i)
    return total


total = sum_even_digits(number)
print(f"Сумма чётных чисел: {total}")
