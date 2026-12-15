# 2026-11-16 - Разминка: `first_letters(s)` ✅


def first_letters(s):
    s = s.split()
    letters = []
    for i in s:
        letters.append(i[0])
    return letters


output = first_letters("")

print(output)
