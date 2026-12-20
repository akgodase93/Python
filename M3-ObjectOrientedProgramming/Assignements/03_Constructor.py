#Exercise 1 – Employee constructor


#Create an Employee class with:
#- Constructor accepting name, emp_id, and salary.
#- Store all three using self.
#- Create two objects with different employee details.
#- Create display_details() to print the details.

class Employee:
    def __init__(self,name, emp_id, salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
    
    def display_details(self):
        print("Name: ",self.name)
        print("Employee ID: ",self.emp_id)
        print("Salary: ",self.salary)

emp=Employee("Rahul",101,50000.0)
emp1=Employee("Priya",105,40000.0)

emp.display_details()
emp1.display_details()

#Exercise 2 – Student class
#Create a Student class:
#- Constructor accepts name, roll_no, and marks.
#- Create a method display_result().
#- If marks are 40 or above, print Pass; otherwise, print Fail.
#- Create two student objects.