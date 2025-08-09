from functools import reduce
numbers=[1,2,3,4,5]
sum=reduce(lambda x,y:x+y,numbers)
print(sum)
string=["hii ","hello ","how are you"]
line=reduce(lambda x,y:x+y, string)
print(line)
string_1=["venkat","raja","vijayraj","ram"]
filteredValue =list(filter(lambda x: len(x)<5,string_1))
print(filteredValue)
string_2=["arun","amul","venkat","vijay","kamal"]
filters=list(filter(lambda x:str(x).startswith("a"),string_2))
print(filters)