# Question 41: Write a Python program to create a user-defined module containing a function to calculate the square of a number and import it into another program.

# Importing our custom module 'math_utils.py'
import math_utils

num = 7
result = math_utils.square(num)

print("Number:", num)
print(f"Square of {num} using math_utils module:", result)
