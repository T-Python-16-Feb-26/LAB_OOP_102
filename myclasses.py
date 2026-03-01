class BankAccount:
    def __init__(self, account_holder, initial_balance=0):
        if isinstance(initial_balance, (int, float)):
            if initial_balance < 0:
                raise ValueError("Initial balance cannot be negative")
        else:
            raise Exception("Invalid initial balance: must be non-negative number")
        self.account_holder = account_holder
        self.initial_balance = initial_balance
    
    def deposit(self, money_deposit):
        if not isinstance(money_deposit, (int, float)) or money_deposit <= 0:
            raise Exception("Invalid deposit: must be positive number")
        self.initial_balance += money_deposit
        return self.initial_balance
    
    def withdraw(self, money_withdraw):
        if not isinstance(money_withdraw, (int, float)) or money_withdraw <= 0:
            raise Exception("Invalid withdrawal: must be positive number")
        if money_withdraw > self.initial_balance:
            raise ValueError("Insufficient funds")
        self.initial_balance -= money_withdraw
        return self.initial_balance
    
    def get_balance(self):
        return self.initial_balance
    
    def get_account_holder(self):
        return self.account_holder
