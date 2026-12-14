#Exercise 1 – Basic function
#Create a function called welcome_message() that prints Welcome to Python Functions. Call it three times.

def welcome_message():
    print("Welcome to Python Functions")

welcome_message()
welcome_message()
welcome_message()

#Exercise 2 – Employee details
#Create a function that accepts employee name, ID and department as parameters and prints all three details.

def employee_details(name, id, department):
    print(f"\nName: {name}\nID: {id}\nDepartment: {department}")

employee_details("Ram",100,"Mechanical")

#Exercise 3 – Calculator
#Create four functions for addition, subtraction, multiplication and division. 
#Each function should accept two numbers and return the result.

def addition(a,b):
    return a+b

def subtraction(a,b):
    return a-b

def multiplication(a,b):
    return a*b

def division(a, b):
    if b == 0:
        return None
    return a / b

result = division(10, 0)

if result is None:
    print("Error: Division by zero")
else:
    print("Division:", result)

print("Addition: ",addition(10,20))
print("Subtraction: ",subtraction(10,20))
print("Multiplication: ",multiplication(10,20))
print("Division: ",division(10,20))

#Exercise 4 – Even or Odd
#Create a function is_even(number) that returns True if the number is even, otherwise False.
print("\n")
def is_even(number) :
    if number % 2 == 0:
        print("Even",number)
        return True
    else:
        print("Odd",number)
        return False

print("Is number even??",is_even(4)) 

#Exercise 5 – Default arguments
#Create a function employee_details(name, department='QA', salary=30000). 
# Call it with default values and with custom values.

print("\nExercise 5 – Default arguments")
def employee_details(name, department='QA', salary=30000):
    print(f"Name: {name}")
    print(f"Department: {department}")
    print(f"Salary: {salary}")

print("A. Function call Default values")
employee_details("Sakshi")
print("\nB. Function call with custom values...")
employee_details(salary=400000.00, department="DEV", name="Ashu")

#Exercise 6 – *args
#Create a function calculate_total(*numbers) that accepts any number of values and returns their sum.
print("\nExercise 6 – *args")
def calculate_total(*numbers):
    return sum(numbers)

print("Calculated Total :",calculate_total(10,20,30,5))

#Exercise 7 – **kwargs
#Create a function that accepts employee information using **kwargs and prints each key and value.

print("\nExercise 7 – **kwargs")
def employee_details(**details):
    print(details)

employee_details(
    name="Vina",
    age=26,
    dept="Comp"
)

#Exercise 8 – ETL validation
#Create a function validate_data(source_count, target_count). Return PASS when counts match; 
# otherwise return FAIL.
print("\nExercise 8 – ETL validation")
def validate_data(source_count, target_count):

    if source_count == target_count:
        return "PASS"

    elif source_count > target_count:
        return "FAIL: Missing records"

    else:
        return "FAIL: Extra records"


result = validate_data(100000, 99500)

print(result)


#Exercise 9 – String validation
#Create a function validate_username(username) that checks whether the username is empty, 
#shorter than 5 characters, or valid.

print("\nExercise 9 – String validation")

def validate_username(username):

    if username is None:
        return "Username is None"

    username = username.strip()

    if username == "":
        return "Username is empty"

    elif len(username) < 5:
        return "Username is shorter than 5 characters"

    else:
        return "Valid username"


print(validate_username(None))
print(validate_username(" "))
print(validate_username("Ram"))
print(validate_username("Akshay"))

#Exercise 10 – Mini project
#Create a reusable employee validation program with functions for name validation, salary validation, 
#and employee status validation. Return the final validation result

print("\nExercise 10 – Mini project")


def name_validation(name):

    if name is None:
        return False

    name = name.strip()

    if name == "":
        return False

    return True


def salary_validation(salary):

    try:
        salary = float(salary)
        return salary >= 0

    except (ValueError, TypeError):
        return False


def employee_status_validation(status):

    if status is None:
        return False

    status = status.strip().lower()

    if status in ("active", "inactive"):
        return True

    return False


def employee_validation(name, salary, status):

    if (name_validation(name)
            and salary_validation(salary)
            and employee_status_validation(status)):

        return "Valid employee details"

    else:
        return "Invalid employee details"


# Test cases

print(employee_validation("Akshay", -1, "active"))
print(employee_validation("Arun", 50000, "active"))
print(employee_validation("", 50000, "active"))
print(employee_validation("Rahul", "abc", "active"))
print(employee_validation("Raj", 30000, "unknown"))
