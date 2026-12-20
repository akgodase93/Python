#Exercise 2 – Create multiple objects
#Create a class called Student with two methods:
#- student_one() → Print Student Name: Rahul.
#- student_two() → Print Student Name: Priya.
#Create two objects and call the respective methods.

class Student:
    def student_one(self):
        print("Student Name: Rahul")
    def student_two(self):
        print("Student Name: Priya")

st1=Student()
st2=Student()
st1.student_one() #calling class method using first object
st2.student_two() #calling class method using second object

#Exercise 3 – Calculator class
#Create a class called Calculator with four methods:
#- addition()
#- subtraction()
#- multiplication()
#- division()
#Perform calculations using the methods and print the results.

#accepting inputs outside the class that is globaly
#if we want to accept it insde the class will have to use init() method to initialize them inside the class
#or else it will throw an NameError

num1=int(input("Enter the first number: "))
num2=int(input("Enter the second number: "))
class Calculator:
    

    def addition(self, a, b):
        return a+b

    def substraction(self, a,b):
        return a-b
    
    def multiplication(self, a,b):
        return a * b
    
    def division(self, a, b):
        if b != 0:
            return a/b
        else:
            return ("Divide by zero")

cal=Calculator()

print("Addition: ",cal.addition(num1,num2))
print("Substraction: ",cal.substraction(num1,num2))
print("Multiplication: ",cal.multiplication(num1,num2))
print("Division: ",cal.division(num1,num2))
    
