# 2. Why are tuples faster than lists in Python?
# Ans:
# Tuples are generally faster than lists because:

# Immutable: Tuples cannot be modified after creation,
# so Python doesn't need to support operations like adding, removing, or updating elements.

# Less memory: Tuples consume less memory than lists 
# because they have a simpler internal structure.

# Faster access: Tuples can offer slightly faster element access
# because of their simpler implementation.

# No dynamic resizing: Lists can grow or shrink dynamically,
# whereas tuples have a fixed size.
# example:
# tuple of subject code 
subject_tuple = (101, 201, 302, 405, 503, 604)
# tuple of subject code of exam papers
