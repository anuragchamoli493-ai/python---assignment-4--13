# Question 23: Write a function to calculate the average of a list of numbers.

def find_average(numbers):
    total = sum(numbers)
    return total / len(numbers)

# Calling the function
marks = [80, 85, 90, 75, 95]
print("Marks list:", marks)
print("Average marks:", find_average(marks))
