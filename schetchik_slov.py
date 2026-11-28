# 2026-11-18 - Разминка: счётчик слов ✅

words = ["apple", "bob", "apple", "cat", "bob", "apple"]
count = {}
for word in words:
    count[word] = count.get(word, 0) + 1
print(count)  # {'apple': 3, 'bob': 2, 'cat': 1}
