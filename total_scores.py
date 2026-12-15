# 2026-11-17 - Задача 51: `total_scores(path)` ✅


def total_scores(path):
    score = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            name, points = line.split()
            score[name] = score.get(name, 0) + int(points)
    if not score:
        return None
    return score
