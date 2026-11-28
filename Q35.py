# Question 35: Write a function that returns both the sum and product of two numbers.

# Function that returns both the sum and product of two numbers

def sum_and_product(x, y):
    s = x + y
    p = x * y
    return s, p

# Calling the function
s_res, p_res = sum_and_product(5, 6)
print("Numbers: 5 and 6")
print("Sum     =", s_res)
print("Product =", p_res)
