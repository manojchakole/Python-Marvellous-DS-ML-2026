# 7. What is the Boolean data type in Python?
# List all values that evaluate to False.

# Ans:
# The bool data type represents truth values, mainly used in decision making and conditional statements.
# - Represents True or False
# - Used in decision making and conditions
# - Internally stored as integers (True - 1, False - 0)

flag = True
print(flag)             # True
print(type(flag))       # <class 'bool'>

flag = False
print(bool(flag))

# list of all values that evaluates to false
print(bool(None))
print(bool(0))
print(bool(False))
print(bool(""))