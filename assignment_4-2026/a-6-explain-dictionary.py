# 6. What is a dictionary in Python?
# Explain:
# - Key - value pair
# - Why keys must be immutable
# - Why duplicate keys are not allowed

# Ans:
# Dictionary
# A Dictionary stores data as key-value pairs.

# 1. Key - Value Pair
# Each dictionary element contains two parts:

# Key: Used to identify or access a value.

# Value: The data associated with that key.

# 2. Why must dictionary keys be immutable?
# Dictionary keys must be hashable, meaning their hash value must remain stable
# while they are used as dictionary keys.
# Immutable objects satisfy this requirement.
# Python uses the hash of a key to efficiently locate its corresponding value.

# 3. Why are duplicate keys not allowed?
# Dictionary keys must be unique because each key identifies one value.
# If you insert the same key again, Python updates the existing value instead of creating another entry.

# Syntax
student = {
"Name":"Amit",
"Age":22,
"Marks":88.90
}
