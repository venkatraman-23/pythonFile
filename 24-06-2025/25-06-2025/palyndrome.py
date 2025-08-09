a=(input("enter the number:  "))
# print(a[::-1])
b = ""
for i in range(len(a)-1,-1,-1):
    b+=a[i]
if(a==b):
    print("its palyndrome:  ",a)
else:
    print("its not palyndrome")
