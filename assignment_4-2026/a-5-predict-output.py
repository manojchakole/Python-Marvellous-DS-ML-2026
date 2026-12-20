# 5. Predict the output:
# Explain the reason for change / no change in id().
# Ans:
# here id() function return different values

# Python supports Dynamic typing.
# Here when variable s created the same s variable first refers string "Python"
# In python strings are immutable hence original string cannot be modified.

# When second time s is initialized with s + 3,
# new string string object gets created that is concatenated with 3
# And then it creates "Python3" string object 

s = "Python"
print(id(s))
s = s + "3"
print(id(s))

# O/P:
# assignment_4-2026$ python a-5-predict-output.py
# 139741300702832
# 139741300996544
