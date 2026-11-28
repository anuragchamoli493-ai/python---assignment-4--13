# Question 49: Write a program to create a user-defined module for student marks calculation and use it in another Python program.

# Importing our custom module 'marks_calc.py'
import marks_calc

student_name = "Anurag Chamoli"
roll = 13
marks_list = [85, 90, 78, 88, 92]

total = marks_calc.calculate_total(marks_list)
percentage = marks_calc.calculate_percentage(marks_list)
grade = marks_calc.get_grade(percentage)

print("Student:", student_name, "(Roll No:", roll, ")")
print("Marks in 5 subjects:", marks_list)
print("Total Marks =", total)
print("Percentage  =", percentage, "%")
print("Grade       =", grade)
