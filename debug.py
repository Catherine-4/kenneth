class BankAccount:
    def __init__(self, balance=0):
        self.balance = balance
    
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}, balance is now {self.balance}")
    
    def withdraw(self, amount):
        self.balance -= amount
        print(f"Withdrew {amount}, balance is now {self.balance}")

account = BankAccount(100)