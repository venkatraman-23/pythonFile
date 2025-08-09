set_users=[]
def createuser():
    name=input("enter your name:  ")
    age=int(input("enter your age:  "))
    return {"name":name,"age":age}
while(True):
    val=createuser()
    set_users.append(val)
    r=int(input("do you want enter another user:"))
    if(r!=1):
        break
print(set_users)