#3. Types of inheritance in Python
print("#3.1 Single inheritance--> One child class inherits from one parent class")


class Employee:
    def employee_details(self):
        print("Employee details")

class Tester(Employee):
    def tester_details(self):
        print("Tester Details...")
tester=Tester()
tester.employee_details()
tester.tester_details()


