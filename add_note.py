# 2026-11-11 - Задача 46: дневник ✅ (20:12, сам, с одной ошибкой по дороге)


def add_note(text):
    with open("diary.txt", "a", encoding="utf-8") as f:
        f.write(f"{text}\n")


add_note("first day")
add_note("second day")

with open("diary.txt", encoding="utf=8") as f:
    number = f.read().splitlines()

print(len(number))
