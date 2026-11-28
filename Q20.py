# Question 20: Write a function to reverse a given string.

def reverse_string(s):
    rev = ""
    for ch in s:
        rev = ch + rev
    return rev

# Calling the function
sample_str = "Python"
print("Original string:", sample_str)
print("Reversed string:", reverse_string(sample_str))
