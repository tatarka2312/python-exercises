# 2026-11-08 - Задача 30: сколько раз встречается каждый символ ✅

text = input("Введите ваше слово: ")


def count_chars(text):
    count = {}
    for i in text:
        count[i] = count.get(i, 0) + 1
    return count


count = count_chars(text)
print(count)
