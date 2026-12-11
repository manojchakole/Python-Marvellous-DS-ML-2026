#4.what is the purpose of getsizeof()?
#In Python, getsizeof() is used to find how much memory an object gets or occupies, measured in bytes.
#It is available in Python's sys module.
#different data types occupy different amounts of memory.
import sys

a = 10
b = 10.5
c = "Hello"
d = [10, 20, 30]

print("integer sizeof: ", sys.getsizeof(a))
print("float sizeof: ", sys.getsizeof(b))
print("string sizeof: ", sys.getsizeof(c))
print("list sizeof: ", sys.getsizeof(d))

#why is memory size different for different data types?
#Ans:
#Because every data type has a different internal object memory structure 
#and requires different information to be stored.
#A Python object needs memory for:
#Object information.
#Type information and other info.
#The actual integer value.