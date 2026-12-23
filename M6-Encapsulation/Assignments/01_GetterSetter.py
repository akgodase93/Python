print("\n#Exercise 1 – Employee encapsulation")

#Create an Employee class with:
#- Constructor accepting name and salary.
#- Make salary a private variable.
#- Create a getter method get_salary().
#- Create a setter method set_salary().
#- Salary must be greater than zero.
#- Create an employee object and test valid and invalid salary updates.

class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

    def getSalary(self):
        return self.__salary

    def setSalary(self,newSalary):
        if newSalary >0:
            self.__salary=newSalary
            print("Salary updated successfully with ",newSalary)
        else:
            print("Salary must be greater than zero: ",newSalary)

emp=Employee("Radha",100000.0)

print("Get the current salary: ",emp.getSalary())

emp.setSalary(110000.0)
print("Get the Updated Salary: ",emp.getSalary())

emp.setSalary(-120000.0)
print("Verify the Salary: ",emp.getSalary())