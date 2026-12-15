# 2026-11-05 - Задача 25: чётные и нечётные цифры

number = input("Введите число: ")


def count_even_odd(number):
    even_count = 0
    odd_count = 0
    for i in number:
        if int(i) % 2 == 0:
            even_count += 1
        else:
            odd_count += 1
    return even_count, odd_count


print(count_even_odd(number))
