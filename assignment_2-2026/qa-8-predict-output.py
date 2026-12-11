x = input("enter number: ")
print(type(x))

# O/P:
# enter number: 234
# <class 'str'>

# explain why?
# In Python, the input() function always returns a string (str),
# independent of what the user enters.
# python cannot automatically know what data type value the user will enter.
# Python treats all input as text i. e. string format