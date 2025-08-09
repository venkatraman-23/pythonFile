a=int(input("enter the value A:  "))
b=int(input("enter the value B:  "))
print("1.addition")
print("2.subraction")
print("3.multiplication")
print("4.division")

while(True):
    option=int(input("enter your choise:  "))
    match option:
        case 1:
            print("Addition:  ",a+b)
            
        case 2:
            print("subraction:  ",a-b)
            
        case 3:
            print("Multiplication:  ",a*b)
            
        case 4:
            print("Division:  ",a/b)
            
        case default:
            print("invalid option")
            break