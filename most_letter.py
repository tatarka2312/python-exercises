# 2026-11-09 - Задача 38 (бонус) — решена ✅ (11:10), сам по подсказкам

text = input("Enter your word or words: ")


def most_letter(text):
    result = {}
    new_text = text.lower().split()
    if not new_text:
        return None
    for i in new_text:
        if i[0] not in result:
            result[i[0]] = []
        result[i[0]].append(i)
    total_letter = 0
    leader = "a"
    for letter, amount in result.items():
        if len(amount) > total_letter:
            leader = letter
            total_letter = len(amount)
    return leader, total_letter


if most_letter(text) is None:
    print("No words")
else:
    leader, total_letter = most_letter(text)
    print(f"{leader}: {total_letter}")
