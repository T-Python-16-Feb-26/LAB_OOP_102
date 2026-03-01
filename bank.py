
'''Create a Python class called `BankAccount` that simulates a simple bank account. The class should have the following functionalities:

1. It should have a constructor that accepts the `account_holder` name and initial balance (`initial_balance`), setting the balance to zero if the initial balance is not provided.
2. A method called `deposit` that accepts an amount and adds it to the account balance, and then returns the updated balance.
3. A method called `withdraw` that accepts an amount and subtracts it from the account balance, returning the updated balance, but only if there are sufficient funds in the account. If there are insufficient funds, it should raise an Exception and leave the balance unchanged (make sure to handle the exception when calling the method).
4. A method called `get_balance` that returns the current account balance.
5. A method called `get_account_holder` that returns the name of the account holder.'''

class BankAccount:
    def __init__(self , account_holder:str , initial_balance:float =0 ):
        if not account_holder :
            raise ValueError('account holder name must be valid string')
        if initial_balance <= 0:
            raise ValueError('Initial balance cannot be negative or empty')
        self.__account_holder = account_holder
        self.__initial_balance = initial_balance

    def deposit(self, amount):
        if amount <= 0 :
            raise ValueError('The deposit amount must be greater than zero or must be a multiple of 50.')
        if amount %50 !=0 :
            raise ValueError('The deposit amount must be greater than zero or must be a multiple of 50..')
        
        self.__initial_balance += amount
        return self.__initial_balance

    def withdraw(self , amount):
        if amount <= 0:
            raise ValueError('the withdraw amount must be greater than zero or must be a multiple of 50.')
        if amount %50 != 0:
            raise ValueError('the withdraw amount must be greater than zero or must be a multiple of 50.')
        
        if amount > self.__initial_balance:
            raise Exception("Insufficient balance.")
        self.__initial_balance -= amount
        return self.__initial_balance
    
    def get_balance(self):
         return self.__initial_balance
    
    def get_account_holder(self):
        return self.__account_holder

        
        


