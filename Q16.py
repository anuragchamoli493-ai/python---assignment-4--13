# Question 16: Write a function to find the greatest among three numbers.

def find_greatest(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# Calling the function
greatest = find_greatest(25, 85, 42)
print("Greatest among 25, 85, 42 is:", greatest)
