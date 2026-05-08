class bankaccount:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def deposit(self,amount):
        self.balance=self.balance+amount
    def withdraw(self,amount):
        self.balance=self.balance-amount
    def display(self):
        print(self.name,"the balance is: ",self.balance)

rakesh=bankaccount('rakesh',30000)
rakesh.display()
print("--------------------")
rakesh.deposit(20000)
rakesh.display()
print("--------------------")
rakesh.withdraw(2000)
rakesh.display()
print("--------------------")