# 2026-11-05 - Бонус 29 (повторение): слова длиннее трёх букв

text = input("Введите вашу фразу: ").split()


def count_long_words(text):
    count = 0
    for i in text:
        if len(i) > 3:
            count += 1
    return count


count = count_long_words(text)
print(f"Количество слов больше 3 букв: {count}")
