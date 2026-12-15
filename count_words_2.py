# 2026-11-08 - Задача 33 (бонус). Слова без учёта регистра


def count_words(text):
    text = text.lower()
    text = text.split()
    count = {}
    for i in text:
        count[i] = count.get(i, 0) + 1
    return count
