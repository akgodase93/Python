#4. Duck Typing->
#Objects are used based on the methods they have, not their class or inheritance.
#You don't need a shared base class. As long as an object implements the expected method, Python treats it as compatible at runtime.

print("\n#Example 1")
class Bird:
    def fly(self):
        return "flapping wings"

class Airplane:
    def fly(self):
        return "Using jet engines"

def launch(obj):
    print(obj.fly())

launch(Bird())
launch(Airplane())

print("\n#Example 2")

class Selenium:
    def execute(self):
        print("Executing Selenium Automation")

class Pytest:
    def execute(self):
        print("Executing Pytest test cases")

class API:
    def execute(self):
        print("Executing API testing")

def run_test(tools):
    tools.execute()

run_test(Selenium())
run_test(Pytest())
run_test(API())