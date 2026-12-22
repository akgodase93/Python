#super() allows a child class to access methods defined in its parent class according to Python's method resolution order.
#It is commonly used to call the parent constructor.
#Calls the parent constructor without directly naming the parent class.
#This also supports cooperative multiple inheritance when used consistently.

print("\n#Example without super()")

class Employee:
    def __init__(self,name,eid):
        self.name=name
        self.eid=eid

class Tester(Employee):
    def __init__(self,name,eid,skill):       #repeated constructor to initilize the child class properties with inherited parent properties
        self.name=name                        #repeated the parent initialization logic.
        self.eid=eid
        self.skill=skill
    def display_details(self):          
        print("Employee Name: ",self.name)
        print("Employee ID: ",self.eid)
        print("Skills: ",self.skill)

tester=Tester("Raju",101,"Automation")
tester.display_details()


print("\nImproved example using super()")
class Employee1:
    def __init__(self,name,eid):
        self.name=name
        self.eid=eid

class Tester1(Employee1):
    def __init__(self,name,eid,skills):
        super().__init__(name,eid)          #accessing super class constrctor here to assign its properties to child class constructor
        self.skills=skills
    def display(self):
        print("Employee Name: ",self.name)
        print("Employee ID: ",self.eid)
        print("Skills: ",self.skills)

test=Tester1("Tina",105,"Python")
test.display()