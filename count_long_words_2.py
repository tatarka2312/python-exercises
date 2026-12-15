# 2026-11-23 - Разминка: `count_long_words(text, length)` ✅

text = input("Введите ваши слова: ").split()
length = int(input("Введите вашу длинну: "))


def count_long_words(text, length):
    count = 0
    for i in text:
        if len(i) >= length:
            count += 1
    return count


count = count_long_words(text, length)
print(f"Количество слов больше {length} букв: {count}")
