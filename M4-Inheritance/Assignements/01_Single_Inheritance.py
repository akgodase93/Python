#Exercise 1 – Single inheritance

#Create a parent class Employee:
#- Constructor accepts name and emp_id.
#- Method display_employee() prints employee details.
#Create a child class Tester(Employee):
#- Add method testing_skills().
#- Print Skills: Python, Selenium, Pytest.
#Create an object of Tester and call both methods.

class Employee:
    def __init__(self,name,emp_id):
        self.name=name
        self.emp_id=emp_id
    def display_employee(self):
        print("Employee Name:",self.name)
        print("Employee ID:",self.emp_id)

class Tester(Employee):
    def testing_skills(self):
        print("Skills: Python, Selenium, Pytest")

tester=Tester("Rayan",1001)
tester.display_employee()
tester.testing_skills()