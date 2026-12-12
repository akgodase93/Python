#Exercise 1
#Create three variables: employee_name, employee_id and experience. Assign suitable values and print them.

#example 1
employee_name="Akshay"
employee_id=101
experience=8
print("Employee Name: ", employee_name)
print("Employee ID: ", employee_id)
print("Experience: ", experience)

#example2   
employee_name, employee_id , experience = "Akshay", 101, 8
print(employee_name, employee_id , experience)

#Exercise 2
#Create a variable salary = 50000. Update it to 60000 and print the latest value.
salary = 50000
print("Initial Salary: ", salary)
salary = 60000
print("Updated Salary: ", salary)


#Exercise 3
#Create two variables a = 10 and b = 20. Swap their values 

#example 1
a = 10
b = 20
print("Before swapping: a =", a, "b =", b)
a = a + b  # a becomes 30
b = a - b  # b becomes 10
a = a - b  # a becomes 20
print("After swapping: a =", a, "b =", b)

#example 2
a=10
b=20
c=a
a=b
b=c
print("After swapping: a =", a, "b =", b)

#Exercise 4
#Create source_count = 1000 and target_count = 950. Print whether the counts match.
source_count = 1000
target_count = 950
if source_count == target_count:
    print("Counts match")
else:
    print("Counts do not match")

    #Exercise 5
    #Identify which variable names are valid: employee_name, 1employee, employee2, employee-name, total_salary, class.

    #Valid variable names: employee_name, employee2, total_salary
    #Invalid variable names: 1employee, employee-name, class
    