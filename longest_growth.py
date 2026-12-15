# 2026-11-05 - Бонус 27: самая длинная «лестница» вверх

number = input("Введите число: ")


def longest_growth(number):
    count = 0
    count_g = [0]
    for i in range(1, len(number)):
        if number[i] > number[i - 1]:
            count += 1
            count_g.append(count)
        else:
            count_g.append(count)
            count = 0
    return count_g


count_g = longest_growth(number)
print(f"Самая длинная лестница: {max(count_g)}")
