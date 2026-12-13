#Python Conditional Statements
#Condtional statements are used to perform different actions based on different conditions. 
# In Python, we have the following conditional statements:
#1. if statement
#2. if-else statement
#3. if-elif-else statement 

#1. if statement -> The if statement is used to test a specific condition. 
# If the condition is true, the block of code inside the if statement is executed. 
# If the condition is false, the block of code is skipped.
age=20
if age>=18:
    print("You are eligible to vote.")  

#2. if-else statement -> The if-else statement is used to test a specific condition.
# If the condition is true, the block of code inside the if statement is executed.
# If the condition is false, the block of code inside the else statement is executed.   
age=16
if age>=18:
    print("You are eligible to vote.")
else:
    print("You are not eligible to vote.")

#3. if-elif-else statement -> The if-elif-else statement is used to test multiple conditions.
# If the first condition is true, the block of code inside the if statement is executed.
# If the first condition is false, the next condition is tested.
# If the second condition is true, the block of code inside the elif statement is executed.
# If the second condition is false, the block of code inside the else statement is executed.
marks=85
if marks>=90:
    print("Grade: A")
elif marks>=80:
    print("Grade: B")
elif marks>=70:
    print("Grade: C")
else:
    print("Grade: D")

#4. Nested if statement -> The nested if statement is used to test multiple conditions.
# If the first condition is true, the block of code inside the if statement is executed.
# If the first condition is false, the next condition is tested.
employee_active = True
employee_salary = 45000

if employee_active:
    print("Employee is Active")

    if employee_salary >= 40000:
        print("Eligible for Bonus")
    else:
        print("Not Eligible for Bonus")

else:
    print("Employee is Inactive")