from account import BankAccount

name = input("Enter you name: ")
initial_money = float(input("Press 0: "))

user_acc = BankAccount(name, initial_money)

while True:
    print(f"\n--- Welcome {user_acc.get_account_holder()}! ---")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")
    
    choice = input("Choose an option (1-4): ")

    if choice == "1":
        amount = float(input("How much to deposit? "))
        user_acc.deposit(amount)
        print(f"Success! New balance: {user_acc.get_balance()}")

    elif choice == "2":
        amount = float(input("How much to withdraw? "))

        try:
            user_acc.withdraw(amount)
            print(f"Success! Remaining balance: {user_acc.get_balance()}")
        except Exception as error_msg:
            print(f"Transaction Failed: {error_msg}")

    elif choice == "3":
        print(f"Current Balance: {user_acc.get_balance()}")

    elif choice == "4":
        print("Thank you for banking with us!")
        break
    else:
        print("Invalid choice, try again.")