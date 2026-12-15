# 2026-11-03 - Задача 18 — простые числа до N ✅

a = int(input("Ваше число: "))


def is_prime(a):
    if a < 2:
        return False
    for i in range(2, a - 1):
        if a % i == 0:
            return False
    return True


primes = [x for x in range(2, a + 1) if is_prime(x) == True]

print(primes)
