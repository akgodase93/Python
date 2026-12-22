#Multilevel inheritance-->A class inherits from a child class, creating a chain of inheritance.

print("#3.3 Multilevel inheritance")

class Employee:             #Parent class
    def employee_details(self):
        print("Employee details...")

class Tester(Employee):     #Child class: Tester class inherits the properties of Employee class
    def testing(self):
        print("Tester details...")

class Automation(Tester):   #Grand Child: utomation class inherits the properties of Tester class directly 
    def automation(self):   #and indirectly Employee class via Tester classs
        print("Automation testing")

tester=Automation()
tester.employee_details()
tester.testing()
tester.automation()