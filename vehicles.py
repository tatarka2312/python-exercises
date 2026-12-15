class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def __str__(self):
        return f"{self.brand} (макс. {self.speed} км/ч)"


class ElectricCar(Vehicle):
    def __init__(self, brand, speed, battery_kwh):
        super().__init__(brand, speed)
        self.battery_kwh = battery_kwh

    def __str__(self):
        return (
            f"{self.brand} (макс. {self.speed} км/ч, ,батарея {self.battery_kwh} кВт·ч)"
        )


v = Vehicle("Toyota", 180)
e = ElectricCar("Tesla", 250, 75)
print(v)
print(e)
