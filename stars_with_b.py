# 2026-11-12 - Разминка: `starts_with_b(s)` ✅

s = "Berlin Hamburg Bonn Bremen"


def stars_with_b(s):
    new_words = []
    words = s.split()
    for word in words:
        if word[0] == "B":
            new_words.append(word)
    return new_words


words = stars_with_b(s)
print(words)
