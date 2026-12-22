#Hybrid inheritance--->Hybrid inheritance is a combination of two or more inheritance patterns.

print("#3.5 Hybrid inheritance is a combination of two or more inheritance patterns.")

class Employee:
    def employee_details(self):         #parent class
        print("Employee details...")

class ManualTester(Employee):           #child class1 which inherits the properties of parent class
    def manual_testing(self):
        print("Manual testing...")

class AutomationTester(Employee):        #child class1 which inherits the properties of parent class
    def automation_testing(self):
        print("Automation testing...")

class QAEngineer(ManualTester, AutomationTester): #Inherits the properties of child class 1 & child class 2
    def qa_role(self):                                 #which inherits the parent class
        print("Role: Employee, Automation & Manual Tester")

qa=QAEngineer()

qa.employee_details()
qa.manual_testing()
qa.automation_testing()
qa.qa_role()
