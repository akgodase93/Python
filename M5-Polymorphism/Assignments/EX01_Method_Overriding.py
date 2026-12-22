print("\n#Exercise 1")
#Create a parent class Employee:

#- Method work() prints "Employee is working".

#Create three child classes:
#- ManualTester(Employee)
#- AutomationTester(Employee)
#- ETLTester(Employee)
#Override work() in each child class.
#Expected Output:

#Manual Tester is executing test cases
#Automation Tester is executing Selenium scripts
#ETL Tester is validating source and target data

class Employee:
    def work(self):
        print("Employee is working")

class ManualTester(Employee):
    def work(self):
        print("Manual Tester is executing test cases")

class AutomationTester(Employee):
    def work(self):
        print("Automation Tester is executing Selenium scripts")

class ETLTester(Employee):
    def work(self):
        print("ETL Tester is validating source and target data")

manual=ManualTester()
automation=AutomationTester()
etl=ETLTester()


testers = [
    ManualTester(),
    AutomationTester(),
    ETLTester()
]

for tester in testers:
    tester.work()

manual.work()
automation.work()
etl.work()

