from bank_account import BankAccount

# Create account
account = BankAccount("Razan", 100)

print("Account holder:", account.get_account_holder())
print("Balance:", account.get_balance())

# Deposit
new_balance = account.deposit(50)
print("After deposit:", new_balance)

# Withdraw (successful)
new_balance = account.withdraw(30)
print("After withdraw:", new_balance)

# Withdraw (insufficient funds) + handle exception
try:
    account.withdraw(500)
except Exception as e:
    print("Withdraw failed:", e)

print("Final balance:", account.get_balance())