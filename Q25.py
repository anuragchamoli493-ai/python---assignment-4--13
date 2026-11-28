# Question 25: Write a function to find the length of a string without using the len() function.

def find_length(s):
    count = 0
    for _ in s:
        count = count + 1
    return count

# Calling the function
name = "Python Programming"
print("String:", name)
print("Length calculated without len():", find_length(name))
