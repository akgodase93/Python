#7. Encapsulation: 

7.1 What is encapsulation?-->
#Encapsulation is the OOP concept of bundling data (variables) 
and methods (functions) together inside a class, while controlling how that data is accessed or modified.

#This protects data from accidental modification and keeps your code easier to maintain.

#Python doesn't have strict private or protected keywords. Instead, it relies on naming conventions and a mechanism called as name mangling


#Example: Think about a Bank Account.

Suppose your account balance is ₹50,000.

You should not be able to directly change your balance to ₹1,00,000 without following proper banking rules.

Instead:
- You can check your balance.
- You can deposit money.
- You can withdraw money.
- The class validates every transaction.
This is encapsulation.

#7.2 Access levels/modifiers in Python:

Python uses naming conventions to indicate how attributes and methods should be accessed.

There are three commonly discussed access levels:
Access level	    Syntax	    Meaning
Public	            name	    Accessible from anywhere
Protected	        _name	    Intended for class and subclass use
Private	            __name	    Name-mangled to discourage direct access


A. Public variables
Public variables can be accessed and modified from outside the class.
There is no restriction on directly modifying them.

B. Protected variables (_variable)
A single underscore indicates that an attribute is intended for internal use within the class and its subclasses.
Important: Python does not strictly prevent access to _salary from outside the class. 
The underscore is a convention telling developers to treat it as internal.

C. Private variables (__variable)
A double underscore triggers a Python mechanism called name mangling.
It makes accidental access from outside the class more difficult.

#7.3 Getters and setters:
Suppose you want to protect an employee's salary.
You don't want external code to assign a negative salary.
Instead of allowing direct modification, create methods to retrieve and update the value.
- Getter: reads the value.
- Setter: updates the value after validation.
- Getter provides controlled access.
- Setter validates the new value.

#7.4. Python @property decorator
-Python provides a cleaner way to implement getters and setters using @property.
-Instead of writing separate get_balance() and set_balance() methods, 
Python commonly uses @property to expose controlled access while keeping clean attribute-style syntax.

#How does @property work?
Code	                Purpose
@property	            Defines a getter
@salary.setter	        Defines a setter
emp.salary	            Calls the getter
emp.salary = 60000	    Calls the setter

The important advantage is that you can use normal attribute syntax while keeping validation logic inside the class.

