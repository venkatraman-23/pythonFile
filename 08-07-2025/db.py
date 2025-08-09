from pymongo import MongoClient
client = MongoClient("mongodb://localhost",27017)
bakkery=client.bakkery
products=bakkery.products
