def unique_words(text):
    if not text:
        return None
    text = set(text.split())
    return sorted(text)


text = input("Enter your text: ").lower()

result = unique_words(text)

if result is None:
    print("Empty")
else:
    print(result)
