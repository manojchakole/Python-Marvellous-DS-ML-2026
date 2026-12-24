# 4. Predict the output:

ba = bytearray([65, 66, 67])
ba[0] = 97
print(ba)

# O/P:
# $ python a-4-predict-output.py 
# bytearray(b'aBC')

# Why is this allowed?
# Ans:
# because bytearray is the mutable version of bytes, 
# It allows modification of binary data.
# - It is Mutable version of bytes
# - Programmer can modify individual elements