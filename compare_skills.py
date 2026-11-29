def compare_skills(required, candidate):
    if not required:
        return None
    matched = set(required) & set(candidate)
    missing = set(required) - set(candidate)
    return matched, missing


required = []
candidate = ["python", "git", "json"]

result = compare_skills(required, candidate)

if result is None:
    print("No requirements")
else:
    matched, missing = result
    print(f"Matched: {list(matched)}\nMissing: {list(missing)}")
