# Question 39: Write a program to modify a global variable inside a function using the global keyword.

total = 0   # Global variable

def add_to_total(amount):
    global total   # Telling Python to use the global variable
    total = total + amount
    print("Inside function, modified total:", total)

print("Initial total:", total)
add_to_total(100)
print("Outside function, final total:", total)
