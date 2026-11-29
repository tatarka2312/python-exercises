def price_stats(prices):
    if not prices:
        return None
    maximum = max(prices)
    minimum = min(prices)
    arithmetic_mean = round(sum(prices) / len(prices), 2)

    return minimum, maximum, arithmetic_mean


result = price_stats([])

if result is None:
    print("No prices")
else:
    minimum, maximum, arithmetic_mean = result
    print(f"Minimum: {minimum}")
    print(f"Maximum: {maximum}")
    print(f"Arithmetic mean: {arithmetic_mean}")
