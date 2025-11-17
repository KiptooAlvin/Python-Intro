class BankAccount:
    def __init__(self,owner,balance=0):
        self.balance = balance
        self.owner = owner

    def Withdraw(self,amount):
        if self.balance >= amount:
            self.balance -= amount
        else:
            print('You do not have enough money!')

    def Deposit(self,amount):
        self.balance += amount

    def get_balance(self):
        return self.balance

account=  BankAccount('John',100)
print(account.get_balance())
account.Withdraw(100)
print(account.get_balance())
account.Deposit(500)
print(account.get_balance())