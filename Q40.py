# Question 40: Write a program to demonstrate how local variables behave when two different functions use variables with the same name.

def function_one():
    message = "Hello from Function One"
    print(message)

def function_two():
    message = "Hello from Function Two"
    print(message)

# Each function has its own independent local variable named 'message'
function_one()
function_two()
