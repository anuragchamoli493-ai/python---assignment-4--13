# Question 33: Write a function that accepts a list as an argument and returns its largest element.

# Function that accepts a list as an argument and returns its largest element

def get_max_from_list(lst):
    return max(lst)

# Calling the function
my_numbers = [45, 12, 89, 23, 67]
print("List:", my_numbers)
print("Largest element in list:", get_max_from_list(my_numbers))
