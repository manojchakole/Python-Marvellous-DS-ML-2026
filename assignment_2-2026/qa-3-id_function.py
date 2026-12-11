#1.What does id() return?
a = 10

print(id(a))
#o/p:
#140222957171792

#Ans:
#In CPython, id() function returns the memory address of the object.

#-------------------------------------------------

#2. Is value returned by id() the same for two variables holding the same value?
#Ans:
#it depends on whether two variables refer to the same object or not.

a = 10
b = 10
c = 65

print(id(a))
print(id(b))
print(id(c))

#O/P:
#Same ID
#140222957171792
#140222957171792
#Different ID
#140222957173552
