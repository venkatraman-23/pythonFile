'''class student():
    def __init__(self):
        self.name="venkat"
        self.address="puducherry"
        print("this is constructor....")
    def line(self):
        print("________________________________________________________________")   
s1=student()
print(f"student name: {s1.name}")
print(f"student address: {s1.address}")
s1.line()
class teacher():
    def __init__(self,name,address):
        self.name=name
        self.address=address
    def line(self):
        print("________________________________________________________________")  

t1=teacher("malar","premam")
t2=teacher("jd","master")
print(f"Teacher name: {t1.name}")
print(f"teacher address:{t1.address}") 
t1.line()
print(f"Teacher name: {t2.name}")
print(f"teacher address:{t2.address}")
t2.line()
class employee:
    def __init__(self,name,salary):
        self.name="venkat"
        self.salary=50,000'''
class student:
    def __init__(self,Name,loc):
        self.name=Name
        self.location=loc
    def display(self):
        print("name:  ",self.name)
        print("location: ",self.location)
    def printline(self):
        print("------------------------------------")
        
s1=student("venkat","puducherry")
s2=student("arun","chennai")
s3=student("vijay","thirupur")
s1.display()
s1.printline()
s2.display()
s2.printline()
s3.display()
s3.printline()