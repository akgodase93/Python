#Instance Variables vs Class Variables

#Difference between instance and class variables

#Instance variable	                        Class variable
#Belongs to an object	                    Belongs to the class
#Defined using self	                        Defined directly inside class
#Each object has its own value	            Shared across instances by default
#Usually initialized in __init__()	        Usually defined outside methods
#Access using self.variable or object	    Access using class name or object

#1. What are instance/object variables?
#Instance variables are variables that belong to individual objects.
#Each object maintains its own copy of these variables.
#We generally define instance variables using self inside the constructor.

class Employee:
    
    def __init__(self, name, id, dept):
        self.name=name          #instance variables
        self.id=id              #instance variables
        self.dept=dept          #instance variables

    def display(self):
        print("Name: ",self.name)
        print("Employee ID: ", self.id)
        print("Department: ",self.dept)

print("\n\t******EMPLOYEE DETAILS*******")
emp=Employee("Ram",101,"Operations")
emp.display()

emp1=Employee("Sita", 110, "HR")
emp1.display()


print("\n#2. What are class variables?")
#Class variables are variables shared by all instances of a class.
#They are declared directly inside the class, outside its methods.

class Employee1:
    company="TCS"       #class variable
    def __init__(self, name,id,dept):
        self.name=name
        self.id=id
        self.dept=dept

    def display(self,comp):
        print("Name: ",self.name)
        print("Id: ",self.id)
        print("Department: ",self.dept)
        print("Company: ",comp)
        print("\n")

print("\n\t******EMPLOYEE DETAILS*******")        
emp1=Employee1("Sita",1012,"IT")
emp1.display(Employee1.company) #calling the class variable directly using class name i.e Employee1

emp2=Employee1("Rahul", 102,"Mech")
emp2.display(emp2.company) #Calling the class vairable using object of class i.e emp2

#- company is defined once at the class level.
#- Both objects can access it.
#- You can access it directly using Employee.company.

print("\n Modifying class object using Object: ")
emp1.company="Wipro" #it will only change emp1.company value to wipro not for emp2
emp1.display(emp1.company) 
emp2.display(emp2.company)

print("\n Modifying class object using Class Name: ")
Employee1.company="Wipro" ##it will change company value to all the class objects
emp1.display(Employee1.company)
emp2.display(Employee1.company)