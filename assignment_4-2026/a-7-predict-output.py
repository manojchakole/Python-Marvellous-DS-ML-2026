# 7. Predict the output:
# Why does this happen?

# Ans:
# In Python dictionaries do not allow to enter duplicate keys
# Even when duplicate keys are entered in a dictionary, then last assigned value will be initialized.


d = {1: "One", 1: "ONE", 2: "Two"}
print(d)

# O/P:
# {1: 'ONE', 2: 'Two'}