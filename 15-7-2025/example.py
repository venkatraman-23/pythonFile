import json

def createStudents():
    with open("students.json","r") as file:
        return file.read()
FILE = "students.json"

def loadData():
    with open(FILE,"r") as f:
        return json.loads(f.read())

def saveData(students):
    with open(FILE,"w") as f:
        json.dump(students,f,indent=2)

def createNewStudent():
    id = int(input("Enter the student id: "))
    name = input("Enter the student name: ")
    age = int(input("Enter age: "))
    address = input("Enter the address: ")
    data = {"id":id,"name":name,"age":age,"address":address}
    students = loadData()
    students.append(data)
    saveData(students)
    
   
    
createNewStudent()