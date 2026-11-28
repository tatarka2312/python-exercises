# 2026-11-08 - Задача 31: счётчик голосов (шаг 3) ✅

votes = {}

for vote in ["Yes", "No", "Yes", "No", "Yes"]:
    votes[vote] = votes.get(vote, 0) + 1

print(votes)
