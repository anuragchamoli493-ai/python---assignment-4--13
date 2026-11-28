# Question 9: Write a program to calculate the value of sine, cosine and tangent for a given angle.

import math

angle_deg = 30
# Converting degrees to radians
angle_rad = math.radians(angle_deg)

print("Angle in degrees:", angle_deg)
print("sin(30°) =", round(math.sin(angle_rad), 4))
print("cos(30°) =", round(math.cos(angle_rad), 4))
print("tan(30°) =", round(math.tan(angle_rad), 4))
