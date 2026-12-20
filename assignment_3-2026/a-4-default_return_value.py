# Write a function that does not return anything but prints a message.
# explain the default return value of such function.

def print_default_return_value():
    print("here we are printing only, without returning anything")

return_val = print_default_return_value()
print("return value: ", return_val)     # O/P: return value:  None
print("type of return value: ", type(return_val))     # O/P: type of return value:  <class 'NoneType'>

# Ans: the default value of function that returns nothing is None.
# The data type of none is NoneType