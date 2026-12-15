# 2026-11-09 - Задача 36. Group words by length ✅

text = input("Enter your word or words: ")


def word_length(text):
    result = {}
    new_text = text.lower().split()
    if not new_text:
        return None
    for i in new_text:
        if len(i) not in result:
            result[len(i)] = []
        result[len(i)].append(i)
    return result


output = word_length(text)

if output is None:
    print("No words")
else:
    print(output)
