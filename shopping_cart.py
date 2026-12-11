class ShoppingCart:
    def __init__(self):
        self.items = []

    def add_item(self, name, price):
        if price <= 0:
            return Falsew

        self.items.append((name, price))
        return True

    def total(self):
        return sum(price for name, price in self.items)

    def count(self):
        return len(self.items)


cart = ShoppingCart()

cart.add_item("Coffee", 5)
cart.add_item("Shoes", 60)
cart.add_item("Tea", 3)

print(cart.add_item("Milk", -5))

print("Count:", cart.count())
print("Total:", cart.total())