# Question 37: Write a program to demonstrate the use of global variables inside a function.

# Global variable declared outside any function
university_name = "UTU Dehradun"

def show_university():
    # Can access global variable inside the function
    print("Inside function, accessing global variable:", university_name)

show_university()
print("Outside function, global variable is:", university_name)
