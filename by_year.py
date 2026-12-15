# 2026-11-09 - Продолжение (12:49) — задача 40 (бонус): iPhone по годам


def by_year(iphones):
    result = {}
    for model, year in iphones.items():
        if year not in result:
            result[year] = []
        result[year].append(model)
    return result


print(by_year(iphones))
