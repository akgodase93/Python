#Python Variables

#Creating Variables

name="Akshay"
age=30
experience=8
isLearingPython=True

#Printing Variables Values
print("My name is: ",name)
print("Age: ",age)
print("Expereince: ", experience)
print("Learning Python: ", isLearingPython)

#Updating variable values / Dynamic Typing(Changing data type at the run time)

name=10 #updating  variable name String to integer
age="Thirty" 
experience='C'
isLearingPython=False

print("\nVariable values after updating them")
print("My name is: ",name)
print("Age: ",age)
print("Expereince: ", experience)
print("Learning Python: ", isLearingPython)


#Assigning multiple variables

name, age, city="Amar", 22, "London"
print(name, age, city)

#Assigning the same value to multiple variables
a=b=c=100
print(a,b,c)

#Python naming conventions
#1.Snake Case--Lower case latters -mostly used with variables and function names

employee_name="Akshay"
employee_id=101
employee_city="Pune"
current_employee=True

#2. Camel Case-- First word starts with lowercase & rest Words starts with Uppercase

employeeName="Akshay"
employeeId=101
employeeCity="Pune"
currentEmployee=True

#3. Pascal Case --> Each Word Starts with Uppercase. Genrally used for class names

EmployeeName="Akshay"
EmployeeCity="Pune"
EmployeId=101

