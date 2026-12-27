import time
from functools import wraps


# Задача 1 — декоратор timer
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()

        elapsed = end - start
        print(f"{func.__name__} выполнилась за {round(elapsed, 4)} сек.")
        return result

    return wrapper


# Задача 2 — декоратор announce
def announce(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Вызов {func.__name__}: args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        print(f"Результат {func.__name__}: {result}")
        return result

    return wrapper


# Тестовые функции
@timer
def greet(name):
    time.sleep(0.3)
    return f"Привет, {name}!"


@announce
def multiply(a, b):
    return a * b


# Проверка timer
message = greet("Сергей")
print(message)
print(greet.__name__)

# Проверка announce
multiply(3, 4)
multiply(3, b=5)