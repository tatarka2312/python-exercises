# 2026-11-16 - Новый кусок: строка «имя число» → два значения

line = "Anna 5 five"
name, points = line.split()
print(name, points)
print(type(points))
