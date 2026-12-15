def total_bill(prices, cart):
    total = 0
    for item in cart:
        total += prices.get(item, 0)
    return total


prices = {"coffee": 4, "tea": 3, "cake": 6}
cart = ["coffee", "cake", "coffee", "water"]
print(total_bill(prices, cart))
