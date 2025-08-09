tomato=20
onion=15
garlic=55
num=True
print("tomato")
print("onion")
print("garlic")

while(num):
    item=input("what you need:  ")
    match item:
        case "tomato":
            kg=int(input("how many kg you want:  "))
            print("your amount is:  ",kg*20)
            
        case "onion":
            kg=int(input("how many kg you want:  "))
            print("your amount is: ",kg*15)
            
        case "garlic":
            kg=int(input("how many kg you want: "))
            print("your amount is: ",kg*55)
    choise=input("if you need buy any other vegetables:  ")
    if(choise!="yes"):
        num=False
        
                
        
            