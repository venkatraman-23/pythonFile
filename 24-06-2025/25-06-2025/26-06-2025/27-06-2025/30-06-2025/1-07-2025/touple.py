question_list = [
    {"q":"i) which is national bird of india?","option":("1) peacock","2) dove"),"a":1},
    {"q":"ii) which is national animal of india?","option":("1) Lion","2) Tiger"),"a":2},
    {"q":"iii) how many colours in nation flag?","option":("1) three","2) four"),"a":1},
    {"q":"iv) who is cm in pondicherry?","option":("1) rangasamy","2) narayanasamy"),"a":1},
    {"q":"v) who is cm in tamilnadu?","option":("1) stalin","2)vijay"),"a":1}
    
]
mark=1
for i in question_list:
    for k in i.keys():
        if(k != "a"):
            value = i.get(k)
            if(type(value)==tuple):
                for i in value:
                    print(i)
            else:
                print(value)
    for time in range(len(question_list)):
        actualout = question_list[time]['a']
    user_option = int(input("enter your option:  "))
    if(actualout==user_option):
        mark += 1
        
print(f"the total mark is: {mark}")