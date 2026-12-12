#Type Conversions

#Example 1: String to integer
print("Example 1: String to Integer")
age="30" #String data type
age=int(age) #Converting String to Integer
print("Age:",age)
print("Class:", type(age))

#Example 2: Integer to string
print("\nExample 2: Integer to String")
age=30 #Integer data type
age=str(age) #Converting Integer to String
print("Age:",age)
print("Class:", type(age))  

#Example 3: Integer to float
print("\nExample 3: Integer to Float")
amount=100 #Integer data type
amount=float(amount) #Converting Integer to Float
print("Amount:",amount)
print("Class:", type(amount))

#Example 4: Float to Integer
print("\nExample 4: Float to Integer")
amount=100.50 #Float data type
amount=int(amount) #Converting Float to Integer
print("Amount:",amount)
print("Class:", type(amount))

#example 5: String to Float
print("\nExample 5: String to Float")
amount="100.50" #String data type
amount=float(amount) #Converting String to Float    
print("Amount:",amount)
print("Class:", type(amount))   

#Example 6: Float to String
print("\nExample 6: Float to String")
amount=100.50 #Float data type
amount=str(amount) #Converting Float to String
print("Amount:",amount)
print("Class:", type(amount))

#Example 7: String to Boolean
print("\nExample 7: String to Boolean")
is_current_employee="True" #String data type
is_current_employee=bool(is_current_employee) #Converting String to Boolean
print("Is Current Employee:",is_current_employee)
print("Class:", type(is_current_employee))

#Example 8: Boolean to String
print("\nExample 8: Boolean to String")
is_current_employee=True #Boolean data type
is_current_employee=str(is_current_employee) #Converting Boolean to String
print("Is Current Employee:",is_current_employee)
print("Class:", type(is_current_employee))  

#Example 9: Integer to Boolean
print("\nExample 9: Integer to Boolean")
is_current_employee=1 #Integer data type
is_current_employee=bool(is_current_employee) #Converting Integer to Boolean
print("Is Current Employee:",is_current_employee)
print("Class:", type(is_current_employee))  

#Example 10: Boolean to Integer
print("\nExample 10: Boolean to Integer")
is_current_employee=False #Boolean data type
is_current_employee=int(is_current_employee) #Converting Boolean to Integer
print("Is Current Employee:",is_current_employee)
print("Class:", type(is_current_employee))

#Example 11: String to List
print("\nExample 11: String to List")
employee_details="Akshay,101,10000.50,True" #String data type
employee_details=employee_details.split(",") #Converting String to List
print("Employee Details:",employee_details)
print("Class:", type(employee_details))

