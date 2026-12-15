
def top_words(text, limit=3):
    words = text.lower().split()
    counts = {}

    for word in words:
        word = word.strip(".,")
        
        if not word:
            continue

        counts[word] = counts.get(word, 0) + 1

    result = sorted(
        counts.items(),
        key=lambda item: item[1],
        reverse=True
    )

    return result[:limit]

text = "Python — это сила, а python и код любят практику, практику и ещё раз код."

print(top_words(text))