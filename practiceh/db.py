from db import (getUsers,createUser)
from tabulate import tabulate
from json import *
from bson import ObjectId
from db import DataBase as db

def getUserById(id):
    try:
        student = db.studentCol.find_one({"_id":ObjectId(id)})
        if student:
            student["_id"] = str(student["_id"])
            print(tabulate([student],headers="keys",tablefmt="grid"))
        else:
            print("Student data not found")
    except Exception as e:
        print(e)
        

def deleteUser(id):
    try:
        # response = db.studentCol.find_one_and_delete({"_id":ObjectId(id)})
        response = db.studentCol.find_one_and_update({"_id":ObjectId(id)},{"$set":{"name":"venkatKrishna"}})
        if(response):
            print("student deleted succesfully")
        else:
            print("student is not deleted or id wrong")
        getUsers()
    except Exception as e:
        print(e)
    
# getUserById("68907e1c8c809d8e56caba73")
deleteUser("689323b2601473661f0f636d")
getUsers()

# createUser()