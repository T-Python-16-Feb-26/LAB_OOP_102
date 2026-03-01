class BankAccount:
    def __init__(self,account_holder,initial_balance:float=0.0)->None:
        if not isinstance(account_holder,str) or account_holder.strip() == "":
           raise ValueError("account  holder name must be a non-empty string")
        if not isinstance(initial_balance,(int,float))or initial_balance < 0:
         raise ValueError("initial balance must be a non-negative number")
        self.__account_holder=account_holder
        self.__balance=float(initial_balance)
    def deposit(self,amount:float)->float:
           if not isinstance(amount,(int,float)) or amount <=0:
              raise ValueError("deposit amount must be a positive number")
           self.__balance += amount
           return self.__balance
    def withdraw(self,amount:float)->float:
           if not isinstance(amount,(int,float)) or amount <=0:
              raise ValueError("withdrow amount must be a positive number")
           if amount>self.__balance:
              raise Exception("insufficient funds")
           self.__balance -= amount
           return self.__balance
    def get_balance(self)->float:
         return self.__balance
    def get_account_holder(self)->str:
           return self.__account_holder
    
           
        