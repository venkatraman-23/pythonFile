sum=0
minus=0
mul=1
div=0
def add(*value):
    global sum
    for i in value:
        sum=sum+i
add(1,2,3,4)
print(sum)
def sub(*value):
    global minus
    for i in value:
        minus=minus-i
     
sub(5,6,3)
print(minus)

    
    