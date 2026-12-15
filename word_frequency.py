# 2026-11-12 - Задача 48 — частота слов из файла (вечер, 20:00–20:06)


def word_frequency(path):
    with open(path, encoding="utf-8") as f:
        s = f.read()
        s = s.lower().split()
        if not s:
            return None
        words = {}
        for word in s:
            if word in s:
                words[word] = words.get(word, 0) + 1
        return words


words = word_frequency("names.txt")
if words:
    print(words)
else:
    print("Empty")
