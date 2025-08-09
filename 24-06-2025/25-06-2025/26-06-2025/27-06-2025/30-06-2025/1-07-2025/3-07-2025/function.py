def printoddnums():
    num=int(input("enter the number upto u want:"))
    for i in range(num):
        if(i%2!=0):
            print(i)
    
def convertsentenceintolist(sen):
    a=sen.split(" ")
    print(a)

def countletter(con):
   return (len(con))


printoddnums()
convertsentenceintolist("hii this is venkat")
var=countletter("venkat")  
print(var)