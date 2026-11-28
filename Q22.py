# Question 22: Write a function to find the largest element in a list.

def find_largest(lst):
    largest = lst[0]
    for item in lst:
        if item > largest:
            largest = item
    return largest

# Calling the function
numbers = [14, 56, 92, 13, 44]
print("List:", numbers)
print("Largest element:", find_largest(numbers))
