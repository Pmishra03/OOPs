class Bank(object):
    def __init__(self, acount, balance):
        print("Welcome to XYZ Bank")
        self.__acount = acount  
        self.__balance = balance

    
    def acount_num(self):
        return self.__acount
    
    def balance_amount(self):
        return self.__balance
    
    def withdraw(self, amount):
        if 0 < amount <= self.__balance:
            self.__balance -= amount

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount

access = Bank(123435, 1000)

ac = access.acount_num()
Last = access.balance_amount()
print(f"Acount num = {ac} and Balance Amount = ${Last}")

access.deposit(300)
access.withdraw(500)

update = access.balance_amount()
print(f"Balance Left = {update}")