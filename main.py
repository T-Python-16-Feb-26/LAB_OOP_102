from bank_account import BankAccount

def main():
    try:
        account = BankAccount("Sadeem", 1000)

        print("Account Holder:", account.get_account_holder())
        print("Initial Balance:", account.get_balance())

        # Deposit
        print("After Deposit (500):", account.deposit(500))

        # Withdraw
        print("After Withdraw (300):", account.withdraw(300))

        # Attempt to withdraw more than balance
        print("Attempting to withdraw 2000...")
        print(account.withdraw(2000))

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()