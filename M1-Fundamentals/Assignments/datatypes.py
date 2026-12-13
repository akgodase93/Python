
employee_id = "101"
employee_name = "  Akshay  "
employee_salary = "45000.50"
employee_active = True
employee_middle_name = None

print("Employee ID:", employee_id, type(employee_id))
print("Employee Name:", employee_name, type(employee_name))
print("Employee Salary:", employee_salary, type(employee_salary))
print("Employee Active:", employee_active, type(employee_active))
print("Employee Middle Name:", employee_middle_name, type(employee_middle_name))

# Step 1: Type conversion
employee_id = int(employee_id)
employee_salary = float(employee_salary)

# Step 2: Clean employee name
employee_name = employee_name.strip().upper()

# Step 3: Validate employee status
if employee_active:
    print("Employee is active")
else:
    print("Employee is inactive")

# Step 4: Validate middle name
if employee_middle_name is None:
    print("Employee middle name is NULL")
else:
    print("Employee middle name:", employee_middle_name)

# Step 5: Print values and data types
print("\nEmployee Details:")

print("Employee ID:", employee_id, type(employee_id))
print("Employee Name:", employee_name, type(employee_name))
print("Employee Salary:", employee_salary, type(employee_salary))
print("Employee Active:", employee_active, type(employee_active))
print("Employee Middle Name:", employee_middle_name, type(employee_middle_name))
