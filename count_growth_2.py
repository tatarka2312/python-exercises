# 2026-11-06 - Разминка: `count_growth(number)` по памяти

number = input("Введите ваше число: ")


def count_growth(number):
    count = 0
    for i in range(1, len(number)):
        if number[i] > number[i - 1]:
            count += 1
    return count


count = count_growth(number)
print(f"Вот сколько чисел больше предыдущего: {count}")
