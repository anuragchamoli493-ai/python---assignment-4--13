# Question 36: Write a program to demonstrate the use of local variables inside a function.

def my_function():
    # local_var is created inside this function
    local_var = 100
    print("Inside function: local_var =", local_var)

# Calling the function
my_function()

# Trying to access local_var here would give NameError because it only exists inside my_function
