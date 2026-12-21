#5. Instance methods, class methods and static methods

#A. Instance method
#- Works with individual object data.
#- Uses self as the first parameter.

#B. Class method
#- Works with class-level data.
#- Uses @classmethod.
#- Uses cls as the first parameter.

#C. Static method
#- Does not require self or cls.
#- Used for utility or helper functionality.
#- Uses @staticmethod.

class Employee:

    company="TCS"                           #Class Variable
    def __init__(self,name,id,salary):      #Constructor Method
        self.name=name
        self.id=id
        self.salary=salary

    def display(self):                      #Instance Method
        print("Name: ",self.name)
        print("ID: ",self.id)
        print("Salary: ", self.salary)
        print("Company: ",Employee.company)
    
    @classmethod                            #Class Method
    def change_company(cls,new_company):
        cls.company=new_company

    @staticmethod                           #Static Method
    def calculate_bonus(salary):
        return salary * 0.10

    def display1(self,bonus):               #Instance Method2 with 1 parameter
        print("Name: ",self.name)
        print("ID: ",self.id)
        print("Salary: ", self.salary)
        print("Company: ",Employee.company)
        print("Bonus: ",bonus)

emp=Employee("Rahul",101,500000.0)
emp.display()

Employee.change_company("Wipro")
emp.display()

emp.display1(Employee.calculate_bonus(emp.salary))

