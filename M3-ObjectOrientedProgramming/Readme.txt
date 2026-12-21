#OOP stands for Object-Oriented Programming.

It is a programming approach where we organize code using classes and objects.

Think about an employee management application.

An employee has:
- Properties: Name, ID, Department, Salary.
- Behaviours: Login, Logout, Calculate Salary, Display Details.
In OOP:
- Properties are called attributes.
- Behaviours are called methods.

Module 5 learning roadmap
Lesson	Topic	Priority
1	Classes and Objects	Must know
2	Constructors and self	Must know
3	Instance and Class Variables	Must know
4	Instance, Class and Static Methods	Must know
5	Inheritance	Must know
6	Polymorphism	Must know
7	Encapsulation	Must know
8	Abstraction	Must know
9	Method Overriding and super()	Important

2. #What is a constructor?
#A constructor is a special method that initializes an object's attributes when an object is created.

#In Python, we use:
#def __init__(self):

#Python automatically calls __init__() when you create an object.

3.#Instance Variables vs Class Variables

#Difference between instance and class variables

#Instance variable	                        Class variable
#Belongs to an object	                    Belongs to the class
#Defined using self	                        Defined directly inside class
#Each object has its own value	            Shared across instances by default
#Usually initialized in __init__()	        Usually defined outside methods
#Access using self.variable or object	    Access using class name or object

#3.1. What are instance/object variables?
#Instance variables are variables that belong to individual objects.
#Each object maintains its own copy of these variables.
#We generally define instance variables using self inside the constructor.

#3.#2. What are class variables?
#Class variables are variables shared by all instances of a class.
#They are declared directly inside the class, outside its methods.



5. Instance methods, class methods and static methods
Now let's understand three types of methods in Python.
A. Instance method
- Works with individual object data.
- Uses self as the first parameter.

B. Class method
- Works with class-level data.
- Uses @classmethod.
- Uses cls as the first parameter.

C. Static method
- Does not require self or cls.
- Used for utility or helper functionality.
- Uses @staticmethod.

5. What is inheritance?
Inheritance allows one class to acquire the properties and methods of another class.

In simple words, we can reuse existing code from one class in another class without rewriting it.

Let's understand with an Employee example.

Suppose we have:
- Parent class: Employee
- Child class: AutomationTester
The AutomationTester is an Employee, so it can inherit employee details and methods.

3. Types of inheritance in Python
Python supports five commonly discussed inheritance patterns.
A. Single inheritance
One child class inherits from one parent class.

        Parent: Employee
            |
        Child: Tester

B. Multiple inheritance
One child class inherits from multiple parent classes.

Employee            AutomationSkills
    |                   |
            __
        QAEngineer

C. Multilevel inheritance
A class inherits from a child class, creating a chain of inheritance.

Employee (Grandparent)
        |
Tester (Parent)
        |
AutomationTester (Child)

D. Hierarchical inheritance
Multiple child classes inherit from the same parent class.
                    Employee
                    ___
    |                               |
ManualTester                    AutomationTester

E. Hybrid inheritance
Hybrid inheritance is a combination of two or more inheritance patterns.

For example, a combination of hierarchical and multiple inheritance.

9.1 What is super() in Python?
This is one of the most important concepts in inheritance.

super() allows a child class to access methods defined in its parent class according to Python's method resolution order.

It is commonly used to call the parent constructor.

9.2 What is method overriding?
When a child class provides its own implementation of a method already defined in the parent class, it is called method overriding.



