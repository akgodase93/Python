#2. What is self in Python?
#self represents the current object (instance) of a class.
#It allows each object to store and access its own data.

#Important points about self
#- self is not a Python keyword; it is a naming convention.
#- It is the first parameter of an instance method.
#- It refers to the current object.
#- It helps access instance variables and other instance methods.
#- Python passes the object automatically when you call an instance method.
#Remember: Python's __init__() initializes the object; technically, __new__() is responsible for creating it.

class Employee:
    def __init__(self,name, id, dept):
        self.name=name
        self.id=id
        self.dept=dept

emp=Employee("Akshay",101,"QA")
emp1=Employee("Rutu",102,"QA")
print(f"Name:{emp.name}\nID: {emp.id}\nDepartment: {emp.dept}")
print(f"Name:{emp1.name}\nID: {emp1.id}\nDepartment: {emp1.dept}")

#Constructor with default values
class Employee1:
    def __init__(self, name, id, dept="QA"):
        self.name=name
        self.id=id
        self.dept=dept

    def emp_details(self):
        print("Name: ",self.name)
        print("Id: ",self.id)
        print("Dept: ", self.dept)

emp2=Employee1("Raghu",101) #department value will be default value
emp3=Employee1("Ram",104,"Dev")

emp2.emp_details()
emp3.emp_details()