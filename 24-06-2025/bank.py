customer = "Venkat"
bankName = "Indian Bank"
customerBal = 3000
customer_pin = 2343

available_hundreds = 3
available_five_hundreds = 3
available_atm_cash = available_hundreds * 100 + available_five_hundreds *500

print("please enter your card")
pin =None
while(True):
    
    if(pin == None):
        pin = int(input("Enter your pin : "))
        if(pin != customer_pin):
            print("invalid pin")
            break
   
    print("select 1 for know yr balance...")
    print("select 2 for withdraw")
    print("select 3 for deposit")
    print("select 4 for know ur customer name")
    option = int(input("please select the option: "))
    match option:
        case 1: 
            print("Your balance is ",customerBal)
        case 2:
            withdrawl = int(input("Please enter the amount? "))
            if(withdrawl>customerBal):
                print("Your balance is insufficient")
                break
            elif(withdrawl>available_atm_cash):
                print("Atm service not avialbale")
            else:
                customerBal = customerBal-withdrawl
                print(f"Amount widrawl success:: Rs{withdrawl}/- ",customerBal)
        case 3:
            deposit = int(input("Please enter the deposit amount? "))
            if(deposit>50000):
                print("deposite amount must be less than 50000")
                break
            else:
                customerBal = customerBal+deposit
                print(f"Amount deposite success:: Rs{deposit}/- ",customerBal) 
        case 4:
            print("Customer name ",customer)
        case default:
            print("invalid input")
            break