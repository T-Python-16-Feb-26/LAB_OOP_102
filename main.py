from myclasses import BankAccount

bankaccount1 = BankAccount("Ahmed")

print(f"Account Holder: {bankaccount1.get_account_holder()}, intital Balance: {bankaccount1.get_balance()}")
print(bankaccount1.deposit(5000))
print(bankaccount1.withdraw(4000))
print(bankaccount1.get_balance())
print(bankaccount1.get_account_holder())