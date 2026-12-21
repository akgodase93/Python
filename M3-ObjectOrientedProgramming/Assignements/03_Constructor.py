print("#Exercise 1 – Employee constructor")
#Create an Employee class with:
#- Constructor accepting name, emp_id, and salary.
#- Store all three using self.
#- Create two objects with different employee details.
#- Create display_details() to print the details.

class Employee:
    def __init__(self,name, emp_id, salary):
        self.name=name
        self.emp_id=emp_id
        self.salary=salary
    
    def display_details(self):
        print("Name: ",self.name)
        print("Employee ID: ",self.emp_id)
        print("Salary: ",self.salary)

emp=Employee("Rahul",101,50000.0)
emp1=Employee("Priya",105,40000.0)

emp.display_details()
emp1.display_details()

print("\n#Exercise 2 – Student class")
#Create a Student class:
#- Constructor accepts name, roll_no, and marks.
#- Create a method display_result().
#- If marks are 40 or above, print Pass; otherwise, print Fail.
#- Create two student objects.

class Student:
    def __init__(self, name, roll_no, marks):
        self.name=name
        self.roll_no= roll_no
        self.marks=marks

    def display_result(self):
        print("|Name\t|Roll_No|Marks\t|Result")
        if self.marks>= 40:
            print(self.name,"\t|",self.roll_no,"\t|",self.marks,"\t|","Pass!!!")
        else:
            print(self.name,"\t|",self.roll_no,"\t|",self.marks,"\t|","Fail!!!")
    
stud=Student("Rahul",41,80)
stud.display_result()

stud1=Student("Priya",43,39)
stud1.display_result()

print("\n#- Exercise 3 – Bank account")
  #Create a BankAccount class:
#- Constructor accepts account_holder and balance.
#- deposit(amount) adds money to the balance.
#- withdraw(amount) subtracts money if sufficient balance exists.
#- display_balance() displays the current balance.
#- Create an object with ₹10,000 initial balance.
#- Deposit ₹2,000 and withdraw ₹3,000.
#  Expected final balance: ₹9,000.

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder=account_holder
        self.balance=balance

    def deposit(self,amount):
        if amount>0:
            self.balance+=amount
            print(f"{amount} ₹ deposited to bank account")
            return  self.balance
        else:
            print("Invalid deposit amount:",amount)

    def withdraw(self,amount):
        if  amount<=0:
            print("Invalid amount")
        elif amount<=self.balance:
            self.balance-=amount
            print(f"{amount} ₹ withdrawn from the bank account")
            return self.balance
        else:
            return "Insufficient balance"

    def display_balance(self):
        print("Account Holder:", self.account_holder)
        print("Available Balance: ₹", self.balance)

bank=BankAccount("Raghu",10000)

bank.deposit(2000)
bank.display_balance()
print("\n")
bank.withdraw(3000)
bank.display_balance()

