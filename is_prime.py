# 2026-11-03 - Задача 17 — функция is_prime(n) ✅

a = int(input("Ваше число: "))


def is_prime(a):
    if a < 2:
        return False
    for i in range(2, a - 1):
        if a % i == 0:
            return False
    return True


if is_prime(a):
    print("Простое")
else:
    print("Составное")
