from bank import BankAccount

def main():
    try:
        account = BankAccount("Abdullah", 5000)

        print(f"Account Holder: {account.get_account_holder()}")
        print(f"Initial Balance: {account.get_balance()}")

        #  ايداع مبلغ
        print(f"After Deposit (500):{account.deposit(500)}")

        # سحب مبلغ
        print(f"After Withdraw (1000): {account.withdraw(1000)}")

        # محاولة سحب اكثر من الرصيد 
        print("Attempting to withdraw 7000...")
        print(account.withdraw(7000))

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()