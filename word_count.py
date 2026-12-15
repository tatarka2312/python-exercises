# 2026-11-09 - Оценка дня (10-балльная)


def word_count(text):
    words = text.lower().split()

    if not words:
        return None

    result = {}

    for word in words:
        if word not in result:
            result[word] = 0

        result[word] += 1

    return result


text = input("Enter text: ")
result = word_count(text)

if result is None:
    print("No words")
else:
    print(result)
