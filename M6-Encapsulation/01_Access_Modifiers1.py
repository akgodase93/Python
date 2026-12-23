#1.Encapsulation is the OOP concept of bundling data (variables) and methods (functions) together inside a class, 
#while controlling how that data is accessed or modified.

from os import name


print("\n#Encapsulation: Access Levels/Modifiers")

print("#A. Public Variables(variable): ")       #accessible everwhere
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.salary=salary

emp=Employee("Suraj",950000.0)
print("Employee Name: ",emp.name)                 #accessing public variables
print("Salar: ",emp.salary)                       #accessing public variables

print("\n#Modifying public variables")
emp.salary=200000.0
print("Salary after modification: ",emp.salary)    #modifying public variables


print("\n#B. Protected Variables(_variable): Single Underscore ")     # accessible within class and subclass

class Employee1:
    def __init__(self,name,salary):
        self.name=name
        self._salary=salary

    def display_details(self):
        print("Name: ",self.name)
        print("Salary:",self._salary)


class Tester(Employee1):
    def show_details(self):
        print("Tester Salary: ",self._salary)

tester=Tester("Sandhya",55000.0)
tester.display_details()
tester.show_details()

#Important: Python does not strictly prevent access to _salary from outside the class. 
#The underscore is a convention telling developers to treat it as internal.

tester._salary=56000.0
print(tester._salary)

print("\n#C. Private variables (__variable):Double Underscore") #It makes accidental access from outside the class more difficult.

class Employee3:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

    def display_details(self):
        print("Name: ",self.name)
        print("Salary: ",self.__salary)


emp3=Employee3("Tanuja",52000.0)
emp3.display_details()

print("\nTrying to access class variables: ")
print("Name: ",emp3.name)           #Accessible as its normal public variable
#print(emp3.__salary)               #Not accessible as its private variable & will throw AttributeError

print("\n#Technically access it using the mangled name but we shouldnt do this")
print(emp3._Employee3__salary)
