python=[]
java=[]
name1=input("enter the python student name:  ").split(" ")
name2=input("enter the java student name:  ").split(" ")
python+=name1
java+=name2
python_s=set(python)
java_s=set(java)
print("union:  ",python_s.union(java_s))
print("both class students:  ",python_s.intersection(java_s))
print("python not java:  ",python_s.difference(java_s))
print("java not python:  ",java_s.difference(python_s))
