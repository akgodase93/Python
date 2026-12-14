#Python Functions
#A function is a reusable block of code that performs a specific task.
#Instead of writing the same code multiple times, you can write it once inside a function and call it whenever required.

#Example

def welcome(): #function define
    print("\nWelcome to Python") #execute task

welcome() #call the function
welcome() #again call multiple times whenever required
welcome()

#Keyword	        Description
#def	            Defines a function
#function_name	    Name of the function
#()	                Holds parameters
#:	                Starts the function body
#Indentation	    Defines the function body
#Function call	    Executes the function

#Types of functions in Python
#1. Built-in functions. --> Functions already available in Python.

#print()
#len()
#type()
#max()
#min()
#sum()

#2. User-defined functions --> Functions created by developers using def.

def add_numbers():
    print("\naddition:", 10 + 20)

add_numbers();

print("\n#1. Function without parameters and without return")
def employee_details():
    print("Employee Name: Akshay")
    print("Employee ID: 101")
    print("Department: QA")

employee_details()


print("\n#2. Function with parameters and without return") #-->Parameters allow you to pass data into a function")
def employee_details(name,age,department): #paramters --> passed variable (name,age,department)
    print(f"Employee Name: {name}")
    print(f"Employee Age: {age}")
    print(f"Employee Department: {department}")

employee_details("Akshay", 30, "IT") #arguments--> actual value (Akshay,30, IT)
employee_details("Ajay", 20, "DEV")
employee_details("Ank", 28, "IT")


print("\n#3. Function with parameter & return statement") #--> The return statement sends a result back to the caller.

def add_numbers(a,b):
    print(f"a: {a}, b: {b}")
    return (a+b) 

output=add_numbers(10,20)
print(f"Addition: {output}")

print("\n#4. Function without paramter and with return")

def pi_value():
    return 3.14

print("Pi Value: ",pi_value())

print("\n#5. Function with Default arguments or value")

def employee_details(name,dept="QA"):
    print(f"Name: {name} \nDepartment: {dept}")

employee_details("Arun") #by default department will be 'QA'
employee_details("Raghu","DEV") #QA will repalaced with 'DEV'

print("\n#6. Keyword arguments-> pass arguments using parameter names.") 
employee_details(dept="IT", name="Mayuri") #argument order does not matter when we specify parameter names.

print("\n#7. Variable-length arguments (*args and **kwargs)")
#These are useful when you don't know how many arguments will be passed.
#*args collects positional arguments into a tuple
print("#A. *args argument")
def calculate_sum(*nums):
    print(nums)
    print(f"Nums Total: {sum(nums)}")

calculate_sum(10,20,20,40)

print("\n#B. **kwargs – Multiple keyword arguments")
#**kwargs collects keyword arguments into a dictionary.

def employee_details(**details):
    print(details)

employee_details(
    name="Akshay",
    emp_id=101,
    department="QA"
)

