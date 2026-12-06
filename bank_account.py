class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            return False
        else:
            self.balance += amount
            return True

    def withdraw(self, amount):
        if amount <= 0 or amount > self.balance:
            return False
        else:
            self.balance -= amount
            return True

    def info(self):
        return f"{self.owner}: {self.balance} EUR"


me = BankAccount("Sergey", 100)

print(me.deposit(50))
print(me.deposit(-10))
print(me.withdraw(30))
print(me.withdraw(500))
print(me.info())
