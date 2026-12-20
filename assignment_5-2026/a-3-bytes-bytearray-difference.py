# 3. What is the difference between bytes and bytearray?
# Mention mutability and use cases.

# Ans:
# bytes
# The bytes data type represents an immutable sequence of bytes, 
# mostly used in file handling and networking.
# - Immutable sequence of bytes
# - Values range from 0 to 255
# - Used in file handling and networking

# bytearray
# bytearray is the mutable version of bytes, allowing modification of binary data.
# - Mutable version of bytes
# - Can modify individual elements

# Use-cases
# When to use bytes:
# Reading binary files when modification is not required.
# Sending binary data over a network.
# Working with encoded strings.
# Storing fixed binary information.

# When to use bytearray:
# Modifying binary file contents.
# Editing image or binary data.
# Processing network buffers.
# Updating individual bytes efficiently.

b = bytes([65, 66, 67])
print(b) # b'ABC'
print(type(b)) # <class 'bytes'>

ba = bytearray([65, 66, 67])
ba[0] = 68
print(ba) # bytearray(b'DBC')
print(type(ba)) # <class ‘bytearray'>