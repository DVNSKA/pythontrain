class Bank:

    def __init__(self,name,balance):
        self.name=name
        self._balance=balance
    def __str__(self):
        return f"name{self.name} object"
    def show(self):
        print("balance ",self._balance)
        self._balance+=1000
    def deposit(self,amount):
        self._balance+=amount
    def withdraw(self,amount):
        if self._balance>=amount:
            self._balance-=amount
        else:
            print("insufficient balance")

b1=Bank("abhi",1000)
b1.show()
print(b1)
print(b1._balance)
b1.deposit(200)
b1.withdraw(10000)