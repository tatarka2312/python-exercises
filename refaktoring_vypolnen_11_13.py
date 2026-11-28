# 2026-11-09 - Задача 38 — рефакторинг выполнен ✅ (11:13)

output = most_letter(text)

if output is None:
    print("No words")
else:
    leader, total_letter = output
    print(f"{leader}: {total_letter}")
