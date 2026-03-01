class BankAccount:

    def __init__(self, account_holder, initial_balance=0):

        self.account_holder = account_holder

        # validation
        if initial_balance < 0:
            print("Initial balance cannot be negative. Setting balance to 0.")
            self.balance = 0
        else:
            self.balance = initial_balance


    def deposit(self, amount):

        if amount <= 0:
            raise Exception("Deposit amount must be positive.")

        self.balance += amount
        return self.balance


    def withdraw(self, amount):

        if amount <= 0:
            raise Exception("Withdraw amount must be positive.")

        if amount > self.balance:
            raise Exception(f"Insufficient funds. You can't withdraw {amount} ")

        self.balance -= amount
        return self.balance


    def get_balance(self):
        return self.balance


    def get_account_holder(self):
        return self.account_holder