# Question 30: Write a function to demonstrate keyword arguments.

def student_profile(name, roll, city):
    print(f"Name: {name}, Roll: {roll}, City: {city}")

# Calling using keyword arguments (order does not matter)
student_profile(city="Dehradun", roll=13, name="Anurag Chamoli")
