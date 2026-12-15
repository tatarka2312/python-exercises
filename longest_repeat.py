# 2026-11-05 - Бонус 28: самая длинная серия одинаковых подряд

number = input("Введите число: ")


def longest_repeat(number):
    count = 1
    count_g = [1]
    for i in range(1, len(number)):
        if number[i] == number[i - 1]:
            count += 1
            count_g.append(count)
        else:
            count_g.append(count)
            count = 1
    return count_g


count_g = longest_repeat(number)
print(f"Самая длинная серия: {max(count_g)}")
