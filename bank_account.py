# bank_account.py

class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        if not isinstance(account_holder, str) or not account_holder.strip():
            raise ValueError("Account holder name must be a valid string.")

        if not isinstance(initial_balance, (int, float)) or initial_balance < 0:
            raise ValueError("Initial balance must be a non-negative number.")

        self.__account_holder = account_holder
        self.__balance = initial_balance

    # Deposit method
    def deposit(self, amount):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Deposit amount must be a positive number.")

        self.__balance += amount
        return self.__balance

    # Withdraw method
    def withdraw(self, amount):
        if not isinstance(amount, (int, float)) or amount <= 0:
            raise ValueError("Withdrawal amount must be a positive number.")

        if amount > self.__balance:
            raise Exception("Insufficient funds. Withdrawal denied.")

        self.__balance -= amount
        return self.__balance

    # Getter for balance
    def get_balance(self):
        return self.__balance

    # Getter for account holder
    def get_account_holder(self):
        return self.__account_holder