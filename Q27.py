# Question 27: Write a function that accepts three numbers and returns the greatest number.

# Function that accepts three numbers and returns the greatest number

def max_of_three(x, y, z):
    if x >= y and x >= z:
        return x
    elif y >= x and y >= z:
        return y
    else:
        return z

# Calling the function
print("Greatest among (15, 67, 42) is:", max_of_three(15, 67, 42))
