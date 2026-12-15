# 2026-11-09 - Задача 39 (бонус) — решена ✅ (11:45), сам по подсказкам

text = input("Enter numbers: ")


def split_numbers(text):
    numbers = {"even": [], "odd": []}
    new_text = text.split()
    for number in new_text:
        if number.isdigit():
            if int(number) % 2 == 0:
                numbers["even"].append(int(number))
            else:
                numbers["odd"].append(int(number))
    if not (numbers["even"] or numbers["odd"]):
        return None
    else:
        return numbers


output = split_numbers(text)

if output is None:
    print("No numbers")
else:
    print(output)
