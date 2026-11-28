# 2026-11-09 - Разминка 2: словарь по памяти ✅

shop = {"Bred": 2, "Milk": 3, "Cheese": 4}
shop["Fish"] = 2

print(shop.get("Coca-Cola", 3))

for name, price in shop.items():
    print(f"{name}: {price}")
