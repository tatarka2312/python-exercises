def soft_by_price(products):
    if not products:
        return None
    result = sorted(products, key=lambda products: products["price"])
    return result


products = []

result = soft_by_price(products)

if result is None:
    print("Empty")
else:
    print(result)
