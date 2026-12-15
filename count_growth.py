# 2026-11-05 - Задача 26: сколько раз цифра больше предыдущей

number = input("Введите число: ")


def count_growth(number):
    count = 0
    for i in range(1, len(number)):
        if number[i] > number[i - 1]:
            count += 1
    return count


count = count_growth(number)
print(f"Всего цифр больше предыдущего: {count}")
