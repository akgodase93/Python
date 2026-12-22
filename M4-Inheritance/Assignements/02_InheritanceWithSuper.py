#Exercise 2 – Inheritance with super()

#1.Create a parent class Employee:
#2.Constructor accepts name, emp_id, and salary.
#3.Method display_details() prints employee details.
#4.Create a child class AutomationTester(Employee):
#5.Constructor accepts name, emp_id, salary, and automation_tool.
#6.Use super() to initialize the parent attributes.
#7.Add method display_skills().
#8.Create two objects:

class Employee: #1
    def __init__(self,name, emp_id, salary): #2
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
    
    def display_details(self): #3
        print("Name: ",self.name)
        print("Employee ID:",self.emp_id)
        print("Salary:",self.salary)

class AutomationTester(Employee): #4
    def __init__(self,name,emp_id,salary,automation_tool): #5
        super().__init__(name,emp_id,salary)               #6
        self.automation_tool=automation_tool

    def display_skills(self):                               #7
        print("Skill:",self.automation_tool)

tester=AutomationTester("Akshay", 101, 50000, "Selenium")   #8
tester1=AutomationTester("Rahul", 102, 60000, "Playwright")

print("\n\t*****EMPLOYEE DETAILS********")
tester.display_details()
tester.display_skills()

tester1.display_details()
tester.display_skills()
