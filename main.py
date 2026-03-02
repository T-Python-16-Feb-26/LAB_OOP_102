from bank_account import BankAccount

account1 = BankAccount("Wajn", 1000)

print("Account Holder:", account1.get_account_holder())
print("Initial Balance:", account1.get_balance())

account1.deposit(500)
print("Balance after deposit:", account1.get_balance())

try:
    account1.withdraw(2000)
except Exception as eerror:
    print("Error:", eerror)

print("Account Balance:", account1.get_balance()) 
