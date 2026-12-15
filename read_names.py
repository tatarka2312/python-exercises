# 2026-11-12 - Задача 47: `read_names(path)` ✅


def read_names(path):
    with open(path, encoding="utf-8") as f:
        names = []
        count = 0
        for line in f:
            line = line.strip()
            if line != "":
                names.append(line)
                count += 1
    return names, count


names, count = read_names("names.txt")

print(f"{names}\n {count}")
