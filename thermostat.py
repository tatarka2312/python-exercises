class Thermostat:
    def __init__(self, temperature=20):
        self.temperature = temperature

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if value < 10 or value > 30:
            raise ValueError("Температура должна быть от 10 до 30")
        self._temperature = value

    def __str__(self):
        return f"Термостат: {self.temperature}°C"


t = Thermostat(22)
print(t)                # Термостат: 22°C
t.temperature = 25
print(t)                # Термостат: 25°C

try:
    t.temperature = 45
except ValueError as err:
    print("Ошибка:", err)

print(t)                # осталось 25°C
