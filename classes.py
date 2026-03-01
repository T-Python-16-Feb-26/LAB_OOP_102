class BankAccount:

    def __init__(self, account_holder: str, initial_balance: float = 0):
        self.__account_holder = account_holder
        self.__balance = initial_balance

    def deposit(self, amount: float):
        if not isinstance(amount, (int, float)):
            raise TypeError("Deposit amount must be a number.")
        if amount <= 0:
            raise ValueError("Deposit amount must be positive.")
        self.__balance += amount
        return self.__balance

    def withdraw(self, amount: float):
        if not isinstance(amount, (int, float)):
            raise TypeError("Withdrawal amount must be a number.")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive.")

        if amount > self.__balance:
            raise ValueError("Insufficient funds.")

        self.__balance -= amount
        return self.__balance

    def get_balance(self):
        return self.__balance

    def get_account_holder(self):
        return self.__account_holder