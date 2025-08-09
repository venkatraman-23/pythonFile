def createCustomer():
    customerName = input("Enter customer name: ")
    customerAddress = input("Enter customer address: ")
    customerNumber = int(input("Enter customer number: "))
    basePath = "customers"
    filePath = f"{customerName}.txt"
    file = open(filePath,"a")
    file.write(f"\t customer name:  {customerName}\n\tcustomer address: {customerAddress}\n\tcustomer number: {customerNumber}")
    file.close()
    print("file is created successfully")
def readcustomer(customer):
    file=open(f"{customer}.txt","r")
    print(file.read())
def addproducts(custum):
    file=open(f"{custum}.txt","a")
    pro=input("enter the products:  ")
    pr=int(input("enter the price:  "))
    date=input("enter the date")
    file.write(f"products:{pro}\n\t price:{pr}\n\t date:{date}")

while(True):
    options = int(input("\nPlease enter the option number\nCreate customer for 1:\nread the customer details 2:\nadd products for3 :"))
    if(options==1):
        createCustomer()
    elif (options==2):
        customerName=input("enter the customer name: ")
        readcustomer(customerName)
    elif(options==3):
        customerName=input("enter the customer: ")
        addproducts(customerName)
        
    else:
        break