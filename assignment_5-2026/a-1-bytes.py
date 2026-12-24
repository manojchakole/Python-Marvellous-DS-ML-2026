# 1.What are bytes in Python?
# Why are they immutable?

# Ans:
# bytes
# The bytes data type represents an immutable sequence of bytes, mostly used in file handling and
# networking.
# - Immutable sequence of bytes
# - Values range from 0 to 255
# - Used in file handling and networking

# Bytes are immutable,
# means once a bytes object is created, its values cannot be modified.
# for security purpose, to prevent any accidental modification, bytes are immutable
 
b = bytes([65, 66, 67])
print(b) # b'ABC'
print(type(b)) # <class 'bytes'>