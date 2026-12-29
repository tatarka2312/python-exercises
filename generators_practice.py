def countdown(start):
    current = start
    while current >= 1:
        yield current 
        current-=1


def even_numbers(limit):
    for number in range(limit+1):
        if number % 2 == 0:
            yield number


total = sum(n * n for n in range(20) if n * n > 50)
print(f"Сумма квадратов > 50: {total}")
