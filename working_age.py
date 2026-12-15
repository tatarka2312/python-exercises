# 2026-11-10 - Задача 42: `working_age(ages)` ✅ (итоговая версия)


def working_age(ages):
    result = []
    count = 0
    for name, age in ages.items():
        if age >= 18 and age <= 64:
            result.append(name)
            count += 1
    if not result:
        return None
    return result, count


result = working_age(ages)
if result is None:
    print("Nobody")
else:
    result, count = result
    print(*result)
    print(count)
