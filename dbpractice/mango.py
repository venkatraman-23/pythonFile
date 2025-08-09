from db import studentCol,teacherCol
from tabulate import tabulate
from bson import ObjectId
def createteacher():
    name=input("enter the teacher name: ")
    dept=input("enter the department: ")
    num=int(input("enter the number:  "))
    data={"name":name,"dept":dept,"num":num}
    teacherCol.insert_one(data)
def createUser():
    name = input("Enter name: ")
    age = int(input("Enter age : "))
    job=input("enter the status: ")
    address = input("Enter address : ")
    data = {"name":name,"age":age,"job":job,"address":address}
    studentCol.insert_one(data)
    print("user created sucessfully")

def getUsers():
    teacher = []
    cursor = studentCol.find()
    for i in cursor:
        teacher.append(i)
    print(tabulate(teacher,headers="keys",tablefmt="grid"))

def updateuser():
    id=(input("enter the student id:  "))
    op=input("enter what you want update:")
    res=input("enter updated value: ")
    try:
        response =studentCol.find_one_and_update({"_id":ObjectId(id)},{"$set":{op:res}})
        if(response):
            print("student deleted succesfully")
        else:
            print("student is not deleted or id wrong")
        getUsers()
    except Exception as e:
        print(e)
    



while(True):
    option = int(input("select the options\n1) Create the user\n2) Update the user\n3) View the users\n4) create teacher\n5) update user \n  "))
    match(option):
        case 1:
            createUser()
        case 2:
            pass
        case 3:
            getUsers()
        case 4:
            createteacher()
        case 5:
            updateuser()
        case _:
            print("hello")