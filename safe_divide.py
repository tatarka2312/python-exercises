def save_divide(a, b):
    try:
        result = float(a) / float(b)
    except (ValueError, ZeroDivisionError):
        return None
    return result


a = input("Enter the first number : ")
b = input("Enter the second number: ")

result = save_divide(a, b)

if result is None:
    print("Mistake, dude.")
else:
    print(f"Result: {result}")
