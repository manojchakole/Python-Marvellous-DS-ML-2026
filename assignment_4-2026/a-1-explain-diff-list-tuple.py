# 1.What is the difference between List and Tuple in Python?
# Explain in terms of:
#  Mutability
#  Memory
#  Performance
#  Use cases

# Ans:
# List
# A List is an ordered, mutable collection that stores multiple values.

# Property Supported
# Ordered Yes
# Indexed Yes
# Mutable Yes
# Duplicates Allowed
# Heterogeneous Yes
# Dynamic Size Yes
# Iterable Yes

# Use Cases
# - Student marks
# - Employee names
# - Shopping cart
# - Playlist
# - Task list

# Syntax
# name = [11, 21, 51]
# Batches = ["PPA", "LB", "Python"]

# Example
students = ["Amit", "Rahul", "Sneha"]

# Common Operations
# Access
print(students[0])

# Update
students[1] = "Rohit"

# Add
students.append("Neha")

# for Inserting data
students.insert(1, "Pooja")

# for Deleting data
students.remove("Amit")

# ############################################

# Tuple
# A Tuple is an ordered, immutable collection.
# Syntax
data = (10,20,30)
colors = ("Red","Green","Blue")

# Characteristics

# Ordered Yes
# Indexed Yes
# Mutable No
# Duplicates Allowed
# Heterogeneous Yes
# Dynamic Size No
# Iterable Yes

# Use Cases
# - Date of Birth
# - Coordinates
# - RGB Values
# - Database records
# - Fixed configuration


# Example
location = (18.52,73.85)

# for Access
print(location[0])

# Cannot Update
location[0] = 50
# Produces TypeError