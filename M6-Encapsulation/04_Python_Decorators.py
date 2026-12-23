#4. Python @property decorator
#-Python provides a cleaner way to implement getters and setters using @property.
#-Instead of writing separate getter() and setter() methods, 
#Python commonly uses @property to expose controlled access while keeping clean attribute-style syntax.
print("Example1: Python @property decorator")
class Employee:
    def __init__(self,name,salary):
        self.name=name
        self.__salary=salary

    @property                       #Defines a getter
    def salary(self):
        return self.__salary

    @salary.setter                  #Defines a setter
    def salary(self,newSalary):
        if newSalary >0:
            self.__salary=newSalary
        else:
           print("Salary cannot be negative")

emp=Employee("Nakul",89000.0)
print("Get Current Salary:",emp.salary)         #Calls the getter

emp.salary=95000.0                              #Calls the setter
print("Get the updated salary: ",emp.salary)    #Calls the getter

emp.salary=-95000.0                             #Calls the setter
print("Verify the updated salary: ",emp.salary) #Calls the getter



print("\nExample2: Python @property decorator")

class Product:
    def __init__(self,price):
        self.__price=price

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if value > 0:
            self.__price=value
        else:
            print("Price cannot be negative value...")

item=Product(100)
print("Intial Item Price:",item.price)

item.price=150
print("Updeted item price: ",item.price)

item.price=-160
print("Verify negative item price:",item.price)