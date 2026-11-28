import random


def generate_password(length):
    if length < 4:
        return None
    chars = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$"
    result = ""
    for _ in range(length):
        char = random.choice(chars)
        result += char
    return result


characters = int(input("How many characters are in the password? "))

result = generate_password(characters)

if result is None:
    print("Too short")
else:
    print(result)
