def common_tegs(first, second):
    if not first or not second:
        return None
    result = set(first) & set(second)
    if not result:
        return None
    return sorted(result)


first = ["json", "git"]
second = ["python"]

result = common_tegs(first, second)

if result is None:
    print("No comon tags")
else:
    print(result)
