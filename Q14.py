# Question 14: Write a function to find the square and cube of a given number.

def find_square_and_cube(n):
    sq = n * n
    cb = n * n * n
    return sq, cb

# Calling the function
num = 4
square, cube = find_square_and_cube(num)

print("Number:", num)
print("Square =", square)
print("Cube   =", cube)
