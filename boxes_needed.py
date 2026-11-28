import math


def boxes_needed(items_count, box_size):
    if items_count <= 0 or box_size <= 0:
        return None

    return math.ceil(items_count / box_size)


items_count = int(input("Enter the number of items: "))
box_size = int(input("Enter the box capacity: "))

result = boxes_needed(items_count, box_size)
print("Invalid input" if result is None else result)
