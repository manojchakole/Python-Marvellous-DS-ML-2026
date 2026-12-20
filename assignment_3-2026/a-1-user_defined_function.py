# what is user defined function?
# Ans: A user defined function is a named blocked that performs a specific task.
# It is used for reusability, modularity, and avoid repetition.
# Writing user defined function means easy to understand and maintain
# It is created by programmer using "def" keyword
# After witing "def" keyword, we should provide function-name followed by brackets
# that may or may not contain parameters. Then at the end use the colon : 
# and then next line line must be indented properly


# Write a function to accept two numbers and return their multiplication
def mult(val1, val2):
    return val1 * val2

num1 = int(input("enter num1: "))
num2 = int(input("enter num2: "))

print("Multiplication is: ")
rval = mult(num1, num2)
print(rval)