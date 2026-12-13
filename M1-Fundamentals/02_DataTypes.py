#Data Types in Python
#Type checking using type()

#1. Int Data Type. ->  Represents whole numbers
employee_id=101
print("Int Data Type:", employee_id)
print("Class:", type(employee_id))

#2. Float Data Type --> Represents decimal values
employee_salary=10000.50
print("Float Data Type:", employee_salary)
print("Class:", type(employee_salary))

#3. String Data Type --> Represents a sequence of characters
employee_name="Akshay"
print("String Data Type:", employee_name)
print("Class:", type(employee_name))

#4 . Boolean Data Type --> Represents True or False values
is_current_employee=True
print("Boolean Data Type:", is_current_employee)
print("Class:", type(is_current_employee))

#5. None Data Type --> Represents the absence of a value or a null value
employee_city=None
print("None Data Type:", employee_city)
print("Class:", type(employee_city))



#6. Tuple Data Type --> Ordered collection of elements
employee_details=("Akshay",101,10000.50,True,"Akshay")
print("Tuple Data Type:", employee_details)
print("Class:", type(employee_details))

#7. List Data Type --> Ordered collection of elements
employee_list=["Akshay",101,10000.50,True,"Akshay"]
print("List Data Type:", employee_list)
print("Class:", type(employee_list))

#8. Set Data Type --> Unordered collection of unique elements
employee_set={"Akshay",101,10000.50,True,"Akshay"}
print("Set Data type values:", employee_set)
print("Class:", type(employee_set))

#9. Dictionary Data Type-->Key-Value Pair
employee_dict={
    "name":"Akshay",
    "id":101,
    "salary":10000.50,
    "is_current_employee":True
    }
print("Dictionary Data Type:", employee_dict)
print("Class:", type(employee_dict))

customer_middle_name = None

if customer_middle_name is None:
    print("Middle name is NULL")
else:
    print("Middle name is available")

