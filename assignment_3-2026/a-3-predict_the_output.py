def fun():
    x = 10
    print(x)

fun()
print(x)

# O/P:
# This program will give error after printing value of x from function fun().
# After function call of fun(),the print() function uses variable x to print on console.
# But this x variable is not accessible outside function fun().
# x is a local variable for fun() function.
# Hence it gives error "NameError: name 'x' is not defined"