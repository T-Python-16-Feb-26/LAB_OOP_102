from bankaccount import BankAccount
account1=BankAccount("sara",555)
account2=BankAccount("ali",444)

print(account1.get_account_holder(),"-",account1.get_balance())
print(account2.get_account_holder(),"-",account2.get_balance())
account1.deposit(99)
account2.deposit(299)
print("after deposit:")
print(account1.get_account_holder(),"-",account1.get_balance())
print(account2.get_account_holder(),"-",account2.get_balance())

try:
    account1.withdraw(50)
    print(account1.get_account_holder(),"after withdrawal:",account1.get_balance())
except Exception as e:
    print("error",e)
try:
    account2.withdraw(88)
    print(account2.get_account_holder(),"after withdrawal:",account2.get_balance())
except Exception as e:

    print("error",e)
    