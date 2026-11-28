# Question 4: Write a program to demonstrate type conversion using int(), float() and str().

text_num = "13"

as_int = int(text_num)
as_float = float(as_int)
as_str = str(as_float)

print("Original text:", text_num, type(text_num))
print("Converted to int:", as_int, type(as_int))
print("Converted to float:", as_float, type(as_float))
print("Converted to str:", as_str, type(as_str))
