from bank_account import BankAccount



account1 = BankAccount("Ali", 2000)



print("Account Holder:", account1.get_account_holder())



new_balance = account1.deposit(500)
print("Balance after deposit :", new_balance)



try:
    new_balance = account1.withdraw(200)
    print("Balance after withdraw:", new_balance)

except Exception as e:
    print("Error:", e)



try:
    account1.withdraw(5000)

except Exception as e:
    print("Error:", e)


# final balance
print("Final Balance:", account1.get_balance())