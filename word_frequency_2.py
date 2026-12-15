# 2026-11-12 - Задача 49 — самое частое слово (20:07–20:24)


def word_frequency(path):
    with open(path, encoding="utf-8") as file:
        text = file.read().lower()
    words = text.split()
    if not words:
        return None
    frequency = {}
    for word in words:
        frequency[word] = frequency.get(word, 0) + 1
    return frequency


def most_common_word(path):
    frequency = word_frequency(path)
    if frequency is None:
        return None
    leader = ""
    top_score = 0
    for word, count in frequency.items():
        if count > top_score:
            leader = word
            top_score = count
    return leader, top_score


result = most_common_word("names.txt")

if result is None:
    print("Empty")
else:
    print(result[0], result[1])
