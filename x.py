# s="aoiuytre"
# vow="aeiou"
# count=0
# for i in s:
#     if i in vow:
#         count+=1
# print(count)


# words="this is a test is not funny"
# word="is"
# count=0
# for w in words.split():
#     if w ==word:
#         count+=1
# print(count)





# sen="i am rohith and  i have full stack skills"
# word="i"
# count=0
# for w in sen:
#     if w==word:
#         count+=1
# print(count)


# s="PYTHon"
# count=0
# for i in s:
#     if i in s.upper():
#         count+=1
# print(count)


# s="PYTHon"
# count=0
# for i in s:
#     if i in s.lower():
#         count+=1
# print(count)



# i=12345
# print(len(str(i)))



# list=[2,4,2,34,5,6,2,1,5,4,1,4,7,8,90,50]
# count=0
# for i in list:
#     if i%2==0:
#         count+=1
# print("number of even numbers:",count)



# list=[2,4,2,34,5,6,2,1,5,4,1,4,7,8,90,50]
# count=0
# for i in list:
#     if i%2!=0:
#         count+=1
# print("number of odd numbers:",count)




# list="rraranaraja"

# fre={}
# for x in list:
#     if x in fre:
#         fre[x]+=1
#     else:
#         fre[x]=1
# print(fre)


# list=[1,2,3,4,5,4,2,1,2,1,4]

# fre={}
# for x in list:
#     if x in fre:
#         fre[x]+=1
#     else:
#         fre[x]=1
# print(fre)




# list=[1,2,3,4,2,1,2]
# target=2
# count=0
# for x in list:
#     if x==target:
#         count+=1
# print(count)



# num=[1,2,3,4,5,-9,-3,-3,2]
# count=0
# for i in num:
#     if i>0:
#         count+=1
# print(count)


# num=[1,2,3,4,5,-9,-3,-3,2]
# count=0
# for i in num:
#     if i<0:
#         count+=1
# print(count)


# a="Hi How are You nyc to meet you"
# count=0
# for x in a:
#     if x==" ":
#         count+=1
# print(count)



# list=[1,4,5,6,3,9]
# limit=5
# count=0
# for x in list:
#     if x>limit:
#         count+=1
# print(count)


# list=[2,3,4,5,10,13]
# count=0
# for x in list:
#     if x>1:
#         is_prime=True
#         for i in range(2,int(x**0.5)+1):
#             if x%i==0:
#                 is_prime=False
#                 break
#         if is_prime:
#             count+=1
# print(count)














# l=[3,5,7,9,13]
# count=0
# for i in l:
#     if i>1:
#         is_prime=True
#         for x in range(2,int(i**0.5)+1):
#             if i%x==0:
#                 is_prime=False
#                 break
#         if is_prime:
#             count+=1
# print(count)



# l=[1,4,7,9,16,]
# count=0
# for x in l:
#     if int(x**0.5)**2==x:
#         count+=1
# print(count)



# lst=[1,2,2,3,4]
# count=0
# for x in set(lst):
#     if lst.count(x)>1:
#         count+=1
# print(count)