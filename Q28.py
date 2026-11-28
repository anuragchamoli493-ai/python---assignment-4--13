# Question 28: Write a function to calculate simple interest using arguments and a return statement.

def calculate_simple_interest(principal, rate, time):
    si = (principal * rate * time) / 100
    return si

# Calling the function
p = 5000
r = 6
t = 2

interest = calculate_simple_interest(p, r, t)
print(f"Principal: Rs.{p}, Rate: {r}%, Time: {t} years")
print("Simple Interest = Rs.", interest)
