# 2026-11-17 - Задача 54: `safe_int(text)` ✅

def safe_int(txt):
    try:
        number = int(txt)
    except ValueError:
        return None
    return number


print(safe_int("42"))     # 42
print(safe_int("abc"))    # None
print(safe_int(""))       # None
print(safe_int("7.5"))    # None
