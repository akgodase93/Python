#What is a constructor?
#A constructor is a special method that initializes an object's attributes when an object is created.

#In Python, we use:
#def __init__(self):

#Python automatically calls __init__() when you create an object.

class Employee:

    def __init__(self, name, id, dept):
        self.name=name
        self.id=id
        self.dept=dept
    
    def display_details(self):
        print("\n \t..........Employee Details ........")
        print("Employee Name: ", self.name)
        print("Employee Id: ",self.id)
        print("Employee Department: ",self.dept)

name=input("Enter the employee name: ")
id=int(input("Enter the employee ID: "))
dept=input("Enter the department: ")

emp=Employee(name,id,dept)
emp.display_details();




    