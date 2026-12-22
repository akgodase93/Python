#One child class inherits from multiple parent classes.
print("\n#3.2. Multiple inheritance")  

class Employee:
    def employee_details(self):
        print("Employee details...")

class AutomationSkills:
    def automation_skills(self):
        print("Skills: Python, Selenium, Pytest")

class QAEngneer(Employee, AutomationSkills):                #Inherits properties from 2 parent classes(Employee & AutomationSkills)
    def qa_role(self):
        print("Role: Automation QA")

qa=QAEngneer()
qa.employee_details()
qa.automation_skills()
qa.qa_role()

