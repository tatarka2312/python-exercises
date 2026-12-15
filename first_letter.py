# 2026-11-09 - Задача 37 — решена ✅ (10:30), сам, с первого раза

text = input("Enter your word or words: ")


def first_letter(text):
    result = {}
    new_text = text.lower().split()
    if not new_text:
        return result
    for i in new_text:
        if i[0] not in result:
            result[i[0]] = []
        result[i[0]].append(i)
    return result


output = first_letter(text)
print(output)
