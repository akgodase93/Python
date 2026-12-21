print("#Exercise 1 – Employee class variables")

#Create an Employee class with:
#- Class variable company = "TCS".
#- Constructor accepting name, emp_id, and salary.
#- Instance method display_details().
#- Create three employee objects.
#- Display all employee details, including company.
#Expected company for all three: TCS.

class Employee:
    company="TCS"
    def __init__(self,name,id,salary):
        self.name=name
        self.id=id
        self.salary=salary

    def display_details(self,company):
        print("Name:",self.name,end=", ")
        print("ID:",self.id,end=", ")
        print("Salary:",self.salary,end=", ")
        print("Company:",company,end="")
        print("\n")

print("*******EMPLOYEE DETAILS******")
emp=Employee("Sita",101,50000.0)
emp1=Employee("Ram",102,40000.0)
emp2=Employee("Laxman",103,30000.0)

emp.display_details(emp.company)
emp1.display_details(emp1.company)
emp2.display_details(emp2.company)

print("\n#Exercise 2 – Modify class and instance variables")

#Create a Student class with:
#- Class variable school = "ABC School".
#- Constructor accepting name and marks.
#- Create two objects: Rahul and Priya.
#- Change the school using Student.school = "XYZ School".
#- Change only Rahul's marks to 90.
#- Print both students' details.
#Predict what happens to Priya's marks and both students' school names.

class Student:
    school="ABC School"
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks

    def display_details(self):
        print("Name:",self.name,end=", ")
        print("Marks:",self.marks,end=", ")
        print("School:",self.school)
      

stud=Student("Rahul",85)
stud1=Student("Priya",88)

Student.school="XYZ School"
stud.marks=90

stud.display_details()
stud1.display_details()

