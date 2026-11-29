class BankAccount:
    def __init__(self, owner: str, balance: float):
        if balance < 0:
            raise ValueError("Начальный баланс не может быть <=0")
        self.owner = owner
        self.__balance = balance 

    @property
    def balance(self):
        return self.__balance

    def deposit(self, amount: float):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть >=0")
        self.__balance += amount

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть >=0")
        if amount > self.__balance:
            raise ValueError("МАЛО")
        self.__balance -= amount

    def __str__(self):
        return f"{self.__class__.__name__}(owner={self.owner}, balance={self.__balance})"


class SavingsAccount(BankAccount):
    def __init__(self, owner: str, balance: float, interest_rate: float = 0.05):
        super().__init__(owner, balance)
        self._interest_rate = interest_rate 

    def apply_interest(self):
        interest = self.balance * self._interest_rate
        self.deposit(interest)


class CreditAccount(BankAccount):
    def __init__(self, owner: str, balance: float, credit_limit: float):
        super().__init__(owner, balance)
        self.__credit_limit = credit_limit 

    @property
    def credit_limit(self):
        return self.__credit_limit

    def withdraw(self, amount: float):
        if amount <= 0:
            raise ValueError("Сумма пополнения должна быть >=0")

        available = self.balance + self.__credit_limit
        if amount > available:
            raise ValueError("МНОГО(превышен лимит доступных средств)")

        if amount <= self.balance:
            super().withdraw(amount)
        else:
            own_part = self.balance
            super().withdraw(own_part)                     
            self._BankAccount__balance -= (amount - own_part)  