#what is difference between
a = 10
b = 10

print(id(a))
print(type(b))
print(id(b))
print(type(b))

#and 

a = [10]
b = [10]

print(id(a))
print(type(a))
print(id(b))
print(type(b))

#Ans:

#a = 10
#b = 10

#Above two variables a = 10 and b = 10, refer one integer data type object having value 10
#here both a and b refer to same integer object 10


#And
#a = [10]
#b = [10]

#in this case, a = [10] and b = [10] two separate list objects are created 
#here both a and b refer to two different integers lists objects
