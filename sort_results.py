def sort_results(scores):
    if not scores:
        return None
    return sorted(scores.items(), key=lambda pair: pair[1], reverse=True)


for scores in ({"Anna": 85, "Max": 92, "Leo": 78}, {}):
    result = sort_results(scores)
    if result is None:
        print("No scores")
    else:
        print(result)
