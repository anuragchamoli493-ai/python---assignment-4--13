# Question 48: Write a program to use the math module to calculate the value of a mathematical expression.

import math

# Expression: sqrt(a^2 + b^2) (Pythagoras theorem)
a = 3
b = 4

hypotenuse = math.sqrt(math.pow(a, 2) + math.pow(b, 2))

print(f"Sides: a = {a}, b = {b}")
print("Hypotenuse using sqrt(a^2 + b^2) =", hypotenuse)
