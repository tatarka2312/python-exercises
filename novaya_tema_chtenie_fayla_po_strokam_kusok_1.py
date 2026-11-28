# 2026-11-12 - Новая тема: чтение файла по строкам (кусок 1 и 2)

with open("words.txt", encoding="utf=8") as f:
    for line in f:
        print(repr(line))
