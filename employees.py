class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def yearly_income(self):
        return self.salary * 12

    def __str__(self):
        return f"{self.name} - {self.salary} EUR/мес"


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def yearly_income(self):
        return super().yearly_income() + self.bonus

    def __str__(self):
        return f"{self.name} (менеджер) — {self.salary} EUR/мес + бонус {self.bonus}"


emp = Employee("Alex", 3000)
mgr = Manager("Maria", 4500, 5000)

print(emp)
print("Годовой доход:", emp.yearly_income())  # 36000

print(mgr)
print("Годовой доход:", mgr.yearly_income())  # 59000
