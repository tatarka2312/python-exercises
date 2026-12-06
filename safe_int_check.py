def save_int(value):
    try:
        return int(value)
    except (ValueError, TypeError):
        return None


test = ["42", "abc", None, "-7"]

for i in test:
    result = save_int(i)
    if result is None:
        print("This won’t work, let’s do it again.")
    else:
        print(result)
