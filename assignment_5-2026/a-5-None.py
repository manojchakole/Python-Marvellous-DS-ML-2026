# 5. What is None in Python?
# Ans:
# None is a special constant in Python that represents the absence of a value. 
# Its data type is NoneType.


# Is it the same as 0, False, or empty string?
# Ans:
# It is not the same as 0, False, or an empty string ("").
# they are different values, all four evaluate to False in a Boolean context.
# if we print their data type, we can identify that they different from each other

a = None
b = 0
c = False
d = ""

print(type(a))
print(type(b))
print(type(c))
print(type(d))

# O/P:
# ~/Documents/python_homework_marvellous-11-2026/assignment_5-2026$
# <class 'NoneType'>
# <class 'int'>
# <class 'bool'>
# <class 'str'>