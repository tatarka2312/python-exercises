# 2026-11-08 - Задача 32: частота слов во фразе ✅

text = input("Введите ваши слова: ")

text = text.split()


def count_chars(text):
    count = {}
    for i in text:
        count[i] = count.get(i, 0) + 1
    return count


count = count_chars(text)

for b, a in count.items():
    print(f"{b}: {a}")
