s_pizza=10
m_pizza=5
l_pizza=5
s_pizzaprice=40
m_pizzaprice=80
l_pizzaprice=100
top_price=10
num=True
while(num):
    option=input("which pizza do you want:  ")
    if(option=="s" or option=="small"):
        count=int(input("how many pizza do you want:  "))
        if(count>s_pizza):
            print("stack is unavailable")
            pass
        top=input("do you need topins:  ")
        if(top=="yes"):
            count_t=int(input("how many topins do you want:  "))
            print("your prize:  ",count_t*top_price+count*s_pizzaprice)
        else:
            print("your prize:  ",count*s_pizzaprice)
    elif(option=="m" or option=="medium"):
        count=int(input("how many piza do you want:  "))
        if(count>m_pizza):
            print("stack is unavilable")
            pass
        top=input("do you need topins:  ")
        if(top=="yes"):
            count_t=int(input("how many topins do you want:  "))
            print("your prize:  ",count_t*top_price+count*m_pizzaprice)
        else:
            print("your pize:  ",count*m_pizzaprice)
    elif(option=="l" or option=="large"):
        count=int(input("how many piza do you want:  "))
        if(count>l_pizza):
            print("stack is unavailable")
            pass
        
        top=input("do you need topins:  ")
        if(top=="yes"):
            count_t=int(input("enter your toppins count:  "))
            print("your prize:  ",count_t*top_price+count*l_pizzaprice)
        else:
            print("your prize:  ",count*l_pizzaprice)
        print("your prize:  ",count*100)
        repeat=input("do you need buy another pizza:  ")
        if(repeat!="yes"):
              num=False
    
    