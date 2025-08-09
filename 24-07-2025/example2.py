
class vehicle:
    def start(self):
        print("starting the engine....")

class car(vehicle):
    def drive(self):
        print("driving the car...")

c=car()
c.start()
c.drive()


print("--------------------------------------------------------------------------")
class device:
    def info(self):
        print("this is a device...")
class computer(device):
    def info(self):
        print("thiss is computer....")
class laptop(computer):
    def info(self):
        print("this is laptop.....")
c=computer()
c.info()
l=laptop()
l.info()


class Account:
    def __init__(self,name,balance):
        self.name=name
        self.balance=balance
    def withdraw(self,amount):
        if amount <=0:
            print("your amount will be positive...")  
            
        elif amount<self.balance:
            self.balance=-amount
            print("your withdrawl sucessfully... and your balance is : ",self.balance)
        else:
            print("low balance")
    def deopsit(self):
        amount=int(input("enter your amount:  "))
        if amount<=0:
            print("the amount must be positive.....")
        else:
            self.balance += amount
    def getcurrentbalance(self):
        return self.balance
class Savingsaccount(Account):
    def __init__(self,name,balance):
        super().__init__(name,balance)
    def withdraw(self):
        amount=int(input("enter your amount:  "))
        if amount%100==0:
            if amount <=0:
                print("your amount will be positive or invalid...")  
            elif amount<self.balance:
                self.balance-=amount+10
                print("your withdrawl sucessfully... and your balance is : ",self.balance)
            else:
                print("low balance")
        else:
            print("please round up the value like")
vijay= Savingsaccount("vijay",1000)
print(vijay.getcurrentbalance())
while True:
    vijay.withdraw()


    