from classes import BankAccount


bank_account1= BankAccount("Norah", 1000)

name= bank_account1.get_account_holder()
balance = bank_account1.get_balance()
deposit= bank_account1.deposit(2500)

print(
    f"Account Holder: {name}\n"
    f"The balance is: {balance}\n"
    f"After deposit: {deposit}"
)

print("-"*15)

bank_account2= BankAccount("Sarah")
name2=bank_account2.get_account_holder()
balance2=bank_account2.get_balance()
deposit2= bank_account2.deposit(1500)
withdraw= bank_account2.withdraw(500)

print(
    f"Account Holder: {name2}\n"
    f"The balance is: {balance2}\n"
    f"After deposit: {deposit2}\n"
    f"After withdraw {withdraw}"
)



