#3. Method Overriding
#When a child class defines a method with the same name as one in its parent class, 
#the child's version takes priority for instances of the child class.

class Tester:
    def testing(self):
        print("Perform Software Testing")

class ManualTester(Tester):
    def testing(self):
        print("Perform Manual Testing")

class AutomationTester(Tester):
    def testing(self):
        print("Perform Automation Testing")

class ETLTester(Tester):
    def testing(self):
        print("Perform ETL Testing")

##Same testing() method is inherited and implemented in all 3 child classes(Manual,Automation,ETL) of Tester class

manual=ManualTester()
automation=AutomationTester()
etl=ETLTester()

#All three objects call the same method:
manual.testing() 
automation.testing()
etl.testing()

print("\n#Example 2")
class Shape:
    def area(self):
        return 0

class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side * self.side

print("Area of Square: ",Square(4).area())  # 16
