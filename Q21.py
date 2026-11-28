# Question 21: Write a function to calculate the sum of digits of a number.

def sum_of_digits(n):
    total = 0
    while n > 0:
        digit = n % 10
        total = total + digit
        n = n // 10
    return total

# Calling the function
number = 1234
print("Number:", number)
print("Sum of digits:", sum_of_digits(number))
