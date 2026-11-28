# Question 19: Write a function to check whether a string is a palindrome.

def is_palindrome(text):
    clean = text.lower()
    return clean == clean[::-1]

# Calling the function
word = "madam"
print(f"Is '{word}' a palindrome?:", is_palindrome(word))
