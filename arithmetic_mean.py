# 2026-11-16 - Задача 50: среднее из файла ✅ (17:56–19:26)


def arithmetic_mean(path):
    numbers = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                numbers.append(int(line))
    if not numbers:
        return None
    result = sum(numbers) / len(numbers)
    return result


output = arithmetic_mean("grades.txt")

if output is None:
    print("Empty")
else:
    print(f"Arithmetic mean: {output}")
