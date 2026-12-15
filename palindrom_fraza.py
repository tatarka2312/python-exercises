# 2026-11-02 - Задача 15 — палиндром-фраза ✅

a = str(input("Введите вашу строку, а мы скажем оно палиндром или нет "))
a = a.lower()

a = (
    a.lower()
    .replace(" ", "")
    .replace(".", "")
    .replace(",", "")
    .replace("!", "")
    .replace("?", "")
    .replace("'", "")
)

if a == a[::-1]:
    print("Да")
else:
    print("Нет")
