#7. why does input() always return string?
# Because Python cannot automatically know what data type the user will enter.
# hence Python treats all input as text (a string)
marks = input("Enter your marks: ")

print(marks)
print("by default: ", type(marks))
print("After doing type cast to integer: ", type(int(marks)))

# If the user enters any string, Python produces a "ValueError" 
# because string cannot be converted into an integer.
# O/P:
# Enter your marks: 36788
# 36788
# by default:  <class 'str'>
# After doing type cast to integer:  <class 'int'>

# how can we convert it to another data type?
# We use type conversion functions (also called type casting).
# Ans:
# int() # converts to Integer
int("25") #25

# float() converts to float i.e Decimal number
float("25.5")  #25.5

# str() converts to string 
str(25) #"25"

# bool() converts to boolean data type True or False
bool(1)  #True

