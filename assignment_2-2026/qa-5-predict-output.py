a = 10
b = 10

print(id(a) == id(b))

# o/p:True

# why?
# Above two variables a = 10 and b = 10, refer to one integer data type object
# here both a and b refer to same integer object 10
# refering to the object which gets memory address only once
