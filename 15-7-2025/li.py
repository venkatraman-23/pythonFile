import json
customers = [
    {"name":"venkat","age":32,"number":1234567},
    {"name":"vijay","age":21,"number":6754235},
    {"name":"ajith","age":31,"number":1234545}
]

def createFile(filename):
    file = open(filename,"x")
    file.close()


def writeFile(filename):
    file = open(filename,"w")
    file.write(json.dumps(customers,indent=2))
    file.close()
 
def readFile(filename):
    file = open(filename,"r")
    print(json.loads(file.read()))
createFile("venkat.json")
writeFile("venkat.json")
readFile("venkat.json")