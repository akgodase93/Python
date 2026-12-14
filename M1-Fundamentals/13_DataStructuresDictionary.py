#Dictionary in Python
#A dictionary stores data in key-value pairs

#Dictionary methods
#Method	    Purpose
#keys()	    Returns all keys
#values()	Returns all values
#items()	Returns key-value pairs
#get()	    Retrieves a value safely
#update()	Updates dictionary
#pop()	    Removes a key
#clear()	Removes all elements

print("\n#Example 1: Create a dictionary")
employee={
    "emp_id": 1001,
    "emp_name": "Annu",
    "emp_salary":50000.40,
    "emp_dept": "QA",
    "active":True
}

print("Dictionary: ",employee)
print("Data Type: ", type(employee))


print("\n#Example 2: Access dictionary values")
print("Employee Name: ",employee["emp_name"])
print("Employee Salary: ",employee["emp_salary"])
print("Employee Department: ",employee.get("emp_dept")) #using get method #employee["emp_dept"] 
#raises KeyError if the key doesn't exist.
#employee.get("emp_dept") returns None by default

print("\n#Example 3: Update dictionary values")
employee["emp_dept"]="Automation"
employee["emp_salary"]=80000.50
print("Dictionary post updation: \n",employee);

print("\n#Example 4: Remove/Pop dictionary values")
popped_element=employee.pop("emp_dept")
print("Popped element: ",popped_element)
print("Dictionary post pop operation: \n",employee);

print("\n#Example 5: Iterate through a dictionary")
for key,value in employee.items():
    print(key,": ",value)

print("\n#Example 6: Clear or Removes all elements")
employee.clear() #should be empty
print("Dictionary clear() operation: ",employee);

source_employee = {
    "employee_id": 101,
    "employee_name": "Akshay",
    "salary": 45000,
    "department": "QA"
}

target_employee = {
    "employee_id": 101,
    "employee_name": "Akshay",
    "salary": 45000,
    "department": "QA"
}

if source_employee == target_employee:
    print("ETL Record Validation PASS")
else:
    print("ETL Record Validation FAIL")