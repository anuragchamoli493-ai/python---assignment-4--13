# Question 50: Write a program to create a simple user-defined package containing two modules and import functions from both modules.

# Importing functions from package 'mypackage'
from mypackage import module_a, module_b

# Calling function from module_a
greeting_msg = module_a.greet("Anurag Chamoli")
print("From package module_a:", greeting_msg)

# Calling function from module_b
cube_result = module_b.cube(3)
print("From package module_b: Cube of 3 =", cube_result)
