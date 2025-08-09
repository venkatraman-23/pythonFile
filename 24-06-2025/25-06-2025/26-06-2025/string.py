words=input("enter the passage:  ")
s_count=0
splitedwords=words.split(" ")
print(splitedwords)
for i in splitedwords:
    s_count+=1
    
print(s_count)


# words=input("enter the passage:  ")
# u_count=0
# l_count=0
# n_count=0
# s_count=0
# for i in words:
#     if(i.isupper()):
#         u_count+=1
#     elif(i.islower()):
#         l_count+=1
#     elif(i.isalnum()):
#         n_count+=1
#     else:
#         s_count+=1
        

# print("upper case:  ",u_count)
# print("lower case:  ",l_count)
# print("number:  ",n_count)
# print("special character:  ",s_count)
        
        