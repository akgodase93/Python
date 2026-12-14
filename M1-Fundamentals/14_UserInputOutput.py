#Python User Input and Output

print("1. Python Output - print()") #The print() function displays information on the screen.

#Example 1: Print a message
print("Welcome to Python")
print("Learning Python for QA Automation")

#Example 2: Print variables
employee_name = "Akshay"
employee_id = 101
employee_salary = 45000

print(employee_name)
print(employee_id)
print(employee_salary)

#Example 3: Print multiple values
employee_name = "Akshay"
employee_id = 101

print("Employee Name:", employee_name, "Employee ID:", employee_id)

#Example 4: Using f-strings
#An f-string is one of the most useful ways to format output in Python.
#Use f before the string and put variables inside {}.

employee_name = "Akshay"
employee_id = 101
employee_salary = 45000

print(f"Employee Name: {employee_name}")
print(f"Employee ID: {employee_id}")
print(f"Employee Salary: {employee_salary}")

#You can also calculate values inside an f-string:
a = 10
b = 20

print(f"Addition: {a + b}")

#Print formatting parameters
#The print() function has useful parameters.

#A. sep
#sep specifies the separator between multiple values.
print("Akshay", "QA", 8, sep=" | ")

#B. end
#end specifies what gets printed at the end. By default, print() adds a newline (\n).
print("Hello", end=" ")
print("Akshay")


#C. Escape characters
#   Escape character	Purpose
#   \n	                New line
#   \t	                Tab space
#   \\	                Backslash
#   \"	                Double quote
#   \'	                Single quote

print("Employee Details\n---------------")
print("Name:\tAkshay")
print("Department:\tQA")

#Python Input – input()
#The input() function accepts information from the user at runtime.

#Example 1: Accept employee name
employee_name = input("Enter Employee Name: ")
print(f"Employee Name: {employee_name}")

#Example 2: Accept employee ID
#The input() function always returns a string, even when the user enters a number.
employee_id = input("Enter Employee ID: ")

print(f"Employee ID: {employee_id}")
print(type(employee_id))

#Type casting with input()
#Example 1: Integer input
employee_id = int(input("Enter Employee ID: "))

print(employee_id)
print(type(employee_id))

#Example 2: Float input
employee_salary = float(input("Enter Employee Salary: "))

print(employee_salary)
print(type(employee_salary))

#Example 3: Add two numbers
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = num1 + num2

print(f"Addition: {result}")

#7. Handling invalid user input
#What happens if someone enters text instead of a number?
#We can handle this using try-except

try:
    employee_salary = float(input("Enter Salary: "))
    print(f"Employee Salary: {employee_salary}")

except ValueError:
    print("Invalid Input! Please enter a numeric salary.")
    
