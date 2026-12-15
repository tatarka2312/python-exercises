# 2026-11-17 - Задача 53: `write_report(path, totals)` ✅


def write_report(path, totals):
    with open(path, "w", encoding="utf-8") as f:
        for name, points in totals.items():
            f.write(f"{name}: {points}\n")


write_report("report.txt", totals)
