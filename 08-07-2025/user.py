from db import products
from tabulate import tabulate
from bson import ObjectId
def createProduct():
    name=input("which product do want add:  ")
    item=int(input("how many product do you add: "))
    data={"name":name,"item":item}
    products.insert_one(data)
def displayProduct():
    i_product = []
    cursor = products.find()
    for i in cursor:
        i_product.append(i)
    print(tabulate(i_product,headers="keys",tablefmt="grid"))



while(True):
    option = int(input("select the options\n1) Update the product\n2) View the product:  "))
    match(option):
        case 1:
            createProduct()
        case 2:
            displayProduct()
        
        case _:
            print("hello")



