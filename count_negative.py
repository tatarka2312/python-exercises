# 2026-11-11 - Разминка: `count_negative(temps)` ✅

temps = []


def count_negative(temps):
    count = 0
    if not temps:
        return count
    count = 0
    for temp in temps:
        if temp < 0:
            count += 1
    return count


result = count_negative(temps)

print(result)
