# 2026-11-08 - Задача 34 (бонус). Самое частое слово


def count_words(text):
    text = text.lower()
    text = text.split()
    count = {}
    for word in text:
        count[word] = count.get(word, 0) + 1
    maximum = max(count, key=count.get)
    return maximum
