# 2026-11-09 - Продолжение (12:49) — задача 40 (бонус): iPhone по годам

def top_year(result):
    result = by_year(result)       # группируем то, что ПРИШЛО в функцию
    if not result:
        return None
    leader = None
    top_score = 0
    for year, model in result.items():
        if len(model) > top_score:
            leader = year
            top_score = len(model)
    return leader, top_score

result = top_year(iphones)
if result is None:
    print("No years")
else:
    leader, top = result
    print(f"in this year {leader} released {top} Iphone")
