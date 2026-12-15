# 2026-11-08 - Бонус: переделка задачи 32 (`.split()` внутри функции) ✅

text = input("Введите ваши слова: ")


def count_words(text):
    text = text.split()
    count = {}
    for i in text:
        count[i] = count.get(i, 0) + 1
    return count


count = count_words(text)

for word, amount in count.items():
    print(f"{word}: {amount}")
