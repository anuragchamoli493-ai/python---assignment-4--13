# Question 13: Write a function to calculate the area of a circle.

def calculate_circle_area(radius):
    pi = 3.14159
    area = pi * radius * radius
    return area

# Calling the function
r = 7
print("Radius:", r)
print("Area of Circle =", round(calculate_circle_area(r), 2))
