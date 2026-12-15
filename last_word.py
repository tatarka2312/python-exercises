# 2026-11-09 - Задача 35. Последнее слово (граничные случаи) ✅

text = input("Введите ваше предложение или слово: ").lower()


def last_word(text):
    new_text = text.split()
    if not new_text:
        return "Нет слов"
    else:
        return new_text[-1]


new_text = last_word(text)
print(new_text)
