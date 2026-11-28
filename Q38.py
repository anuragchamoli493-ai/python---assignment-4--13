# Question 38: Write a program to demonstrate the difference between local and global variables having the same name.

count = 50   # Global variable

def test_scope():
    count = 10   # Local variable with same name
    print("Inside function (local count):", count)

test_scope()
print("Outside function (global count):", count)
