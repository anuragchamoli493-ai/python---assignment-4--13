# Question 32: Write a function to demonstrate variable-length arguments using *args.

def calculate_sum(*numbers):
    total = 0
    for num in numbers:
        total = total + num
    return total

# Calling with different number of arguments
print("Sum of 2 numbers (10, 20)       =", calculate_sum(10, 20))
print("Sum of 4 numbers (5, 10, 15, 20) =", calculate_sum(5, 10, 15, 20))
