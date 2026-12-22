print("#Exercise 4 – QA Automation Challenge")

#Create a parent class TestCase:
#- Constructor accepts test_name.
#- Method execute() prints "Executing generic test".
#Create three child classes:
#- LoginTest
#- RegistrationTest
#- ETLValidationTest
#Override execute() in each child.

#Create a function run_test(test) that calls test.execute().

#Create a list containing all three test objects and execute them using a for loop.

#Expected output:
            #Executing Login Test
            #Executing Registration Test
            #Executing ETL Source-Target Validation

class TestCase:
    def __init__(self, test_name):
        self.test_name=test_name

    def execute(self):
        print(self.test_name,"-Executing generic test")

class LoginTest(TestCase):
    def __init__(self, test_name):
         super().__init__(test_name)

    def execute(self):
        print(self.test_name,"-Executing Login Test")

class RegistrationTest(TestCase):
    def __init__(self, test_name):
         super().__init__(test_name)

    def execute(self):
        print(self.test_name,"-Executing Registration Test")

class ETLValidationTest(TestCase):
    def __init__(self, test_name):
         super().__init__(test_name)

    def execute(self):
        print(self.test_name,"-Executing ETL Source-Target Validation")

def run_test(test):
    test.execute()

login=LoginTest("TC1")
registration=RegistrationTest("TC2")
etl=ETLValidationTest("TC3")

tests = [login, registration, etl]

for test in tests:
    run_test(test)

run_test(login)
run_test(registration)
run_test(etl)