#Local and global variables
#1. Local variable --> A variable created inside a function.
#2. Global variable. -> A variable declared outside a function.


company = "Google" #global variable
def employee():
    salary=50000 #Local variable
    print("Global Vriable--> Company: ", company) 
    print("Local Variable--> Salary: ", salary)

employee()


