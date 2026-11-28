# Question 18: Write a function to check whether a number is prime.

def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

# Calling the function
test_num = 13
if is_prime(test_num):
    print(test_num, "is a PRIME number.")
else:
    print(test_num, "is NOT a prime number.")
