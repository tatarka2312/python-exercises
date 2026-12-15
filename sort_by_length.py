def sort_words(words):
    if not words:
        return None
    result = sorted(words, key=len, reverse=True)
    return result


words = input("Enter your words: ").split()
result = sort_words(words)
if not result:
    print("Empty list")
else:
    print(result)
