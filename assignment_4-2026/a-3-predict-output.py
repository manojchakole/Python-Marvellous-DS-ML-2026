# 3. Predict the output:
# Which will raise error? Why?

lst = [10, 20, 30]
tpl = (10, 20, 30)

lst[0] = 100
tpl[0] = 100

# Ans:
# here tpl = (10, 20, 30)
# tuple object will cause error.
# Because we try to update tuple element with new element,
# since python does not allow to update elements in tuple as tuple is Immutable

# O/P:
# manojnarsingchakole@manojnarsingchakole-VM:~/Documents/python_homework_marvellous-11-2026/assignment_4-2026$ python a-3-predict-output.py
# Traceback (most recent call last):
#   File "/home/manojnarsingchakole/Documents/python_homework_marvellous-11-2026/assignment_4-2026/a-3-predict-output.py", line 8, in <module>
#     tpl[0] = 100
#     ~~~^^^
# TypeError: 'tuple' object does not support item assignment

