# 2026-11-03 - Задача 16 — максимум и минимум без `max()`/`min()`

text = input('Введите числа через пробел: ')
parts = text.split()

nums = []
for p in parts:
    nums.append(int(p))

maximum = nums[0]
minimum = nums[0]

for i in nums:
    if i > maximum:
        maximum = i
    elif i < minimum:
        minimum = i
print(f"Максимальное: {maximum}")
print(f"Минимальное: {minimum}")
