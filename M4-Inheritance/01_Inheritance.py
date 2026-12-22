#Inheritance
#Inheritance allows one class to acquire the properties and methods of another class
#child class can aquire behavior and attributes of parent class
#It can also have its own properties
#constructor is automaticall called once object of an child class is created
#which is used to access both parent and child properties

class Employee:
    def __init__(self, name,emp_id):
        self.name=name
        self.emp_id=emp_id

    def display_details(self):                  #inherits parent class
        print("******Employe Details****")
        print("Name: ",self.name)
        print("Employee ID: ",self.emp_id)

class AutomationTester(Employee):
    def automationSkills(self):
        print("Skills: Python, Selenium, Pytest")

at=AutomationTester("Shilpa",101)
at.display_details()
at.automationSkills()