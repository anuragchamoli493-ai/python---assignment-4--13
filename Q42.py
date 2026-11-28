# Question 42: Write a program to create a module containing functions for addition, subtraction, multiplication and division.

# Importing our custom module 'calculator.py'
import calculator

x = 20
y = 4

print("Calculator Module Functions:")
print("Addition       :", calculator.add(x, y))
print("Subtraction    :", calculator.subtract(x, y))
print("Multiplication :", calculator.multiply(x, y))
print("Division       :", calculator.divide(x, y))
