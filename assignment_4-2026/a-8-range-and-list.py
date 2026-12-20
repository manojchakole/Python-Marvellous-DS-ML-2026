# 8. What is the range data type in Python?
# How is it different from a list of numbers?

# Ans:
# The range is a built-in Python data type used to represent a sequence of numbers, 
# 
# The range data type in Python represents an immutable sequence of integers.
# It is commonly used in for loops with the syntax range(start, stop, step).

# r = range(n) returns range data type object 
# that contains 0 start value, n-1 stop value and step value default 1.  

# The main difference between a range and a list is memory efficiency.
# A range object stores the start, stop, and step information 
# rather than storing all the generated elements individually.

# Therefore, range is generally more memory-efficient when working with large sequences of numbers.

# Remember for interviews
# range() is not a list. It returns a range object, which generates integer values when accessed or iterated over.
