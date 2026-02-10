# data + functions
# wrapping data and functions into a single unit(unit)
# every program that having data and functions are automatically called encapsulated class

class Account:
    def __init__(self, bal, acc):
        self.balance = bal
        self.account = acc

    # debit method
    def debit(self, amount):
        self.balance -= amount
        print("Rs.", amount, " was debited")
        print("total balance = ", self.get_balance())

    def credit(self, amount):
        self.balance += amount
        print("Rs.", amount, " was debited")
        print("total balance = ", self.get_balance())

    def get_balance(self):
        return self.balance

acc1 = Account(10000, 123455)
acc1.debit(1500)
acc1.credit(1000)