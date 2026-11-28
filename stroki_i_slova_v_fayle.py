# 2026-11-11 - Задача 44: строки и слова в файле ✅

with open("words.txt", encoding="utf-8") as f:
    text = f.read()
    if not text:
        print("Empty")
    else:
        print(repr(text))
        print(len(text.splitlines()))
        print(len(text.split()))
