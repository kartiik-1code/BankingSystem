class BankAccount:
    def __init__(self, account_holder, balance=0 ):
        self.account_holder=account_holder
        self.balance=balance
        
    def deposit(self,amount):
        self.balance+=amount
        print(f"Deposited ${amount}. New Balance:${self.balance}")
        
    def withdraw(self,amount):
        if amount<=self.balance:
            self.balance-=amount
            print(f"Withdrew ${amount}. New Balance:${self.balance}")
        else:
            print("Insufficient funds.")
            
    def display_balance(self):
        print(f"Account Holder:{self.account_holder}, Balance: ${self.balance}")
        
account=BankAccount("Kay Kay", 100000)
account.display_balance()
account.withdraw(25000)
