# 2026-11-18 - Задача 55: `total_scores(lines)` ✅

def total_scores(lines):
    total = 0    # sum of valid numbers / сумма корректных чисел
    skipped = 0  # bad lines counter / счётчик плохих строк
    for line in lines:
        try:
            total += int(line)
        except ValueError:
            skipped += 1
    return total, skipped
