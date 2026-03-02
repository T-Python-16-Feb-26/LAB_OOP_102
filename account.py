class BankAccount:
    def __init__(self, account_holder: str, initial_balance: float = 0):
        self.account_holder = account_holder

        if initial_balance < 0:
            self.balance = 0
        else:
            self.balance = initial_balance

    def deposit(self, amount: float):
        if amount <= 0:
            print("You must deposit a positive amount!")
        else:
            self.balance += amount
        return self.balance

    def withdraw(self, amount: float):
        if amount > self.balance:

            raise Exception(f"Insufficient funds! You only have {self.balance}")
        
        self.balance -= amount
        return self.balance

    def get_balance(self):
        return self.balance

    def get_account_holder(self):
        return self.account_holder