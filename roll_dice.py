import random


def roll_dice(count):
    result = []
    if count <= 0:
        return None
    for _ in range(count):
        roll = random.randint(1, 6)
        result.append(roll)
    return result


result = roll_dice(7)

if result is None:
    print("Invalid count")
else:
    print(result)
    print(f"Total: {sum(result)}")
