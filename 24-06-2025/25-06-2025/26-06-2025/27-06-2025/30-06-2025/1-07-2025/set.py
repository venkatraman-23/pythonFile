user=int(input("enter how many student:  "))
biodata=[]

for i in range(user):
    name=input(f"enter the name of student{i+1}:")
    age=input(f"enter the age of student{i+1}: ")
    gender=input(f"enter the gender of student{i+1}: ")
    data = {"name":name,"age":age,"gender":gender}
    biodata.append(data)

for user in biodata:
    for key in user.keys():
        print("| ",end="")
        print(user.get(key),end="")
        print(" "*(10-len(str(user.get(key)))),end="|")
    print()
print("----------------------------------------------------")




