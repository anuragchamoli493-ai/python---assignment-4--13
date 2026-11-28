# Question 47: Write a program to use the random module to generate five random integers.

import random

print("Five random integers between 1 and 100:")
for i in range(5):
    val = random.randint(1, 100)
    print(val, end=" ")
print()
