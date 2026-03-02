from myclasses import BankAccount

bankaccount1 = BankAccount("Ahmed")

print(f"Account Holder: {bankaccount1.get_account_holder()}, intital Balance: {bankaccount1.get_balance()}")
print(bankaccount1.deposit(200))
print(bankaccount1.withdraw(100))
print(bankaccount1.get_account_holder())
print(bankaccount1.get_balance())