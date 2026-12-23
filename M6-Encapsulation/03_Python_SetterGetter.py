#3: Setter & Getter
#- Getter: reads the value.
#- Setter: updates the value after validation

print("\nExample1:Python @property decorator")
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary            #Salary is private. 

    def getSalary(self):                
        return self.__salary            #Getter provides controlled access

    def setSalary(self,newSalary):
        if newSalary >0:
            self.__salary=newSalary      #Setter updates private varibles value with the new value.
            print("Salary updated successfully...With $",newSalary)
        else:
            print( "Invalid salary",newSalary) #for Invalid salary proper error message returned

emp=Employee("Karan",10000.0)

print("Current Salary: ",emp.getSalary())

emp.setSalary(15000.0)
print("Updated Salary: ",emp.getSalary())

emp.setSalary(-11000.0)
print("Verify Updated Salary: ",emp.getSalary()) #Invalid salary does not overwrite the existing value.


