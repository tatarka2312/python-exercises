# 2026-11-23 - Задача 57: `get_age(age)` ✅

age = int(input("Введите ваш возраст: "))


def get_age(age):
    if age < 0 or age > 120:
        raise ValueError("Age must be between 0 and 120")
    return age


try:
    result = get_age(age)
    print(result)
except ValueError as error:
    print(error)
