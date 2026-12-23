
print("#Exercise 3 – QA Test Configuration")

#Create a TestConfiguration class with:
#- Private variable __browser.
#- Private variable __timeout.
#- Use @property for both variables.
#- Browser should accept only chrome, firefox, or edge.
#- Timeout must be greater than zero.
#- Create an object and test valid and invalid updates.
class TestConfiguration:
    def __init__(self,browser,timeout):
        self.__browser=browser
        self.__timeout=timeout

    @property
    def browser(self):
        return self.__browser

    @browser.setter
    def browser(self,value):
        if value.lower() in ["chrome","firefox","edge"]:
            self.__browser=value.lower()
            print("Browser value updated to",self.__browser)
        else:
            print("Unsupported browser!!!",value)
    
    @property
    def timeout(self):
        return self.__timeout
    @timeout.setter
    def timeout(self,value):
        if value>0:
            self.__timeout=value
            print("Timeout value updated to ",self.__timeout)
        else:
            print("Invalid timeout value...",value)


test=TestConfiguration("edge",10)
print("Intial browser value: ",test.browser)
print("Intial timeout value: ",test.timeout)

test.browser="firefox"
test.timeout=30

print("\nUpdated browser value: ",test.browser)
print("Updated timeout value: ",test.timeout)


test.browser="safari"
test.timeout=-40

print("\nVerify Updated browser value: ",test.browser)
print("Verify Updated timeout value: ",test.timeout)

