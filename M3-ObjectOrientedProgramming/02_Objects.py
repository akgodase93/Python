#An object is an instance of a class.
#We create objects using the class name followed by parentheses.

class Employees:
    def employee_details(self):
        print("Employee Name: Akshay")
        print("Employee ID: 101")
        print("Department: QA")
#Creating class object
emp=Employees()

#Calling the class method using class object
emp.employee_details()


#Create multiple objects from one class
emp1=Employees()

#Calling class metod using second class object
emp1.employee_details()

