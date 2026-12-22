print("#Excercise 2:")
#Create three classes:
#- Selenium with method execute().
#- Pytest with method execute().
#- API with method execute().
#Create a function:
#Pass objects of all three classes to run_test().
#Expected output:
    #Running Selenium automation
    #Running Pytest test cases
    #Running API test cases

class Selenium:
    def execute(self):
        print("Running Selenium automation")

class Pytest:
    def execute(self):
        print("Running Pytest test cases")

class API:
    def execute(self):
        print("Running API test cases")

def run_test(tool):
    tool.execute()

#another way of creating and calling objects 

tools = [Selenium(), Pytest(), API()]

for tool in tools:
    run_test(tool)

run_test(Selenium())
run_test(Pytest())
run_test(API())
