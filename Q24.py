# Question 24: Write a function to count vowels in a given string.

def count_vowels(s):
    count = 0
    for ch in s:
        if ch.lower() in ['a', 'e', 'i', 'o', 'u']:
            count = count + 1
    return count

# Calling the function
text = "Anurag Chamoli"
print("Text:", text)
print("Number of vowels:", count_vowels(text))
