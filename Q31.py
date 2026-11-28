# Question 31: Write a function to demonstrate default arguments.

def greeting(name, college="UTU Dehradun"):
    print("Hello", name, "from", college)

# Calling with one argument (uses default college)
greeting("Anurag")

# Calling with two arguments (overrides default)
greeting("Anurag", "Faculty of Technology, UTU")
