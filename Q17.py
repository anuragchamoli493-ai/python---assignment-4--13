# Question 17: Write a function to calculate the factorial of a number.

def get_factorial(n):
    result = 1
    for i in range(1, n + 1):
        result = result * i
    return result

# Calling the function
num = 5
print(f"Factorial of {num} is:", get_factorial(num))
