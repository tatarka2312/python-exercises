class Wallet:
    def __init__(self, balance: int = 0) -> None:
        if balance < 0:
            raise ValueError("Начальный баланс не может быть отрицательным.")

        self.balance = balance

    def deposit(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Депозит не может быть меньше нуля")

        self.balance += amount

    def withdraw(self, amount: int) -> None:
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")
        if amount > self.balance:
            raise ValueError("Недостаточно средств")

        self.balance -= amount
