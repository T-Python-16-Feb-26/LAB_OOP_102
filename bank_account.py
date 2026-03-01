class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        if not account_holder or not isinstance(account_holder, str):
            raise ValueError("Account holder name must be a valid string.")

        if initial_balance < 0:
            raise ValueError("Initial balance cannot be negative.")

        self.__account_holder = account_holder
        self.__balance = initial_balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self.__balance += amount
        return self.__balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        if amount > self.__balance:
            raise Exception("Insufficient funds.")

        self.__balance -= amount
        return self.__balance

    def get_balance(self):
        return self.__balance

    def get_account_holder(self):
        return self.__account_holder