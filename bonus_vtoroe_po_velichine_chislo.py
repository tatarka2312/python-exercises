# 2026-11-03 - Задача 19 (бонус) — второе по величине число ✅

text = input("Введите числа через пробел: ").split()
nums = [int(i) for i in text]

if nums[0] > nums[1]:
    maximum_1 = nums[0]
    maximum_2 = nums[1]
else:
    maximum_1 = nums[1]
    maximum_2 = nums[0]

for i in nums[2:]:
    if i > maximum_1:
        maximum_2 = maximum_1
        maximum_1 = i
    else:
        if i > maximum_2:
            maximum_2 = i

print(f"Максимальное: {maximum_1}")
print(f"Второе по максимальности: {maximum_2}")
