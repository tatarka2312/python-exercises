# 2026-11-10 - Файлы, первый кусок

with open("words.txt", encoding="utf-8") as f:
    text = f.read()
print(repr(text))
