from BankSystem import BankAccount

print("\nWelcome in Bank System\n")

account1 = BankAccount("Reem Almezeal", 100000)
account2 = BankAccount("Khaled Rashed", 220000)

print(account1.get_account_holder())
print(account1.get_balance())

account1.deposit(2000)
print(account1.get_balance())

try:
    account1.withdraw(440000)
except Exception as e:
    print("Sorry:", e)

print("\n-------------------\n")

print(account2.get_account_holder())
print(account2.get_balance())


try:
    account2.withdraw(3000000)
except Exception as e:
    print("Sorry:", e)

print(account2.get_balance())

account2.deposit(2000)
print(account2.get_balance())

try:
    account2.withdraw(440000)
except Exception as e:
    print("Sorry:", e)

try:
    account2.withdraw(3000)
except Exception as e:
    print("Sorry:", e)

print(account2.get_balance())