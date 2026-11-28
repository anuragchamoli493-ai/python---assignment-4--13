# Question 15: Write a function to check whether a number is even or odd.

def check_even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Calling the function
print("13 is:", check_even_odd(13))
print("24 is:", check_even_odd(24))
