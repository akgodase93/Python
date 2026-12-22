#Hierarchical inheritance-->Multiple child classes inherit from the same parent class.
print("#3.4 Hierarchical inheritance")
class Employee:
    def employee_details(self):         #Parent class
        print("Emplpyee details...")

class ManualTester(Employee):           #Child Class1: Inherits the parent class Employee
    def manual_testing(self):
        print("Manual Testing")

class AutomationTester(Employee):       #Child Class2: Inherits the parent class Employee
    def automation_testing(self):
        print("Automation testing")

manual=ManualTester()                   #Creating object of child class1
manual.employee_details()               #accessing Parent class properties
manual.manual_testing()                 #accessing its own class properties

automation=AutomationTester()           #Creating object of child class2
automation.employee_details()           #Accessing properties of Parent class
automation.automation_testing()         #Accessing its own properties
