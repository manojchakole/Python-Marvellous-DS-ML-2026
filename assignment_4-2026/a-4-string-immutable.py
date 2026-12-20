# 4.Explain why strings are immutable in Python.
# What happens internally when you modify a string variable?
# Ans:
# Strings in Python are immutable 
# It means their contents cannot be changed after creation.

# When we modify a string variable, Python does not modify the original string object.
# Instead of replacing or removing old string, pyhton creates or references another string object 
# and updates the variable's reference to point to it.

# example
# String
a = "Hello"
# a[0] = "J"  # TypeError
