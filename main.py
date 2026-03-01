# main.py

from bank_account import BankAccount

# Create account
account = BankAccount("Araa", 1000)

print("Account Holder:", account.get_account_holder())
print("Initial Balance:", account.get_balance())

# Deposit
updated_balance = account.deposit(500)
print("Balance after deposit:", updated_balance)

# Withdraw with exception handling
try:
    updated_balance = account.withdraw(300)
    print("Balance after withdrawal:", updated_balance)

    # Try withdrawing more than available
    account.withdraw(2000)

except Exception as e:
    print("Error:", e)

print("Final Balance:", account.get_balance())