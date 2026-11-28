# 2026-11-06 - Практика словаря, шаг 2 ✅

capitals = {"США": "Вашингтон", "Италия": "Рим", "Германия": "Берлин"}
capitals["France"] = "Paris"

for keys in capitals:
    print(keys)

for country, capital in capitals.items():
    print(country, capital)

print("Италия" in capitals)
print(capitals.get("Japan", "No"))
del capitals["США"]
print(capitals)
