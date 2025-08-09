'''class student():
    def __init__(self,name,stand):
        self.name=name
        self.stand=stand
    
    def location(self,loc):
        self.loc=loc
    def getgender(self,gender):
        self.gender=gender
    def display(self):
        print("_"*30)
        print(f"name:  {self.name}")
        print("stand: ",self.stand)
        print("gender: ",self.gender)
        print("location: ",self.loc)
        print("_"*30)
s1=student("venkat","1st")
s1.getgender("male")
s1.location("puducherry")
s2=student("vijay","2nd")
s2.getgender("male")
s2.location("chennai")
s1.display()
s2.display()'''
from functools import reduce
numbers=[1,2,3,4,5]
mapped=list(map(lambda x:x*x,numbers ))
print(mapped)
filters=list((filter(lambda x:x%2==0,numbers)))
print((filters))
reduced=reduce(lambda x,y:x*y,numbers)
print(reduced)


