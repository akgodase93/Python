
employee_salary = "25000"
employee_active = False

# Tasks:
# 1. Convert employee_salary into float.
# 2. Check whether salary is greater than 20000.
# 3. Check whether employee is active.
# 4. Print "Eligible" only if salary is greater than 20000
#    AND employee is active.
# 5. Otherwise print "Not Eligible".


employee_salary = float(employee_salary)

if employee_salary > 20000 and employee_active:
    print("Eligible")
else:
    print("Not Eligible")
    