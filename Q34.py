# Question 34: Write a function that accepts a string and returns the number of uppercase and lowercase characters.

# Function that accepts a string and returns the number of uppercase and lowercase characters

def count_case_letters(text):
    upper = 0
    lower = 0
    for ch in text:
        if ch.isupper():
            upper = upper + 1
        elif ch.islower():
            lower = lower + 1
    return upper, lower

# Calling the function
sample = "Anurag Chamoli Roll 13"
u, l = count_case_letters(sample)

print("String:", sample)
print("Uppercase count:", u)
print("Lowercase count:", l)
