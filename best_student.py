# 2026-11-17 - Задача 52: `best_student(path)` ✅


def best_student(path):
    result = total_scores(path)
    if not result:
        return None
    leader = None
    top_score = None
    for name, points in result.items():
        if top_score is None:
            top_score = points
            leader = name
        if points > top_score:
            top_score = points
            leader = name
    return leader, top_score


output = best_student("scores.txt")
if not output:
    print("Empty")
else:
    print(*output)
