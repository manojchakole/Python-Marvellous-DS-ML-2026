# What is the difference between 
# -   function with parameters
# -   function without parameters?
# Ans: 
# -   function with parameters
# This is a function that accepts parameters to perform specific task.
# Then at the time calling of that function, values can be provided either from programmer or
# from already written expression/program at runtime.
# We can provide reference variables which are already initialized with some values to the functions.

# -   function without parameters
# This is a function that does not accept parameters while defining function.
# Also at time of calling function, programmer does not provide parameters to that function.

# In python, built-in funtions as well as user defined functions exist with and without parameters.

# function without parameters
def print_greet_message():
    print("Welcome to the world of sports football")

# function with parameters
def calculate_area_of_rectangle(length, width):
    return length * width

print_greet_message()

print("Area of playground: ")
g_len = int(input())
g_width = int(input())

g_area = calculate_area_of_rectangle(g_len, g_width)
print(g_area)