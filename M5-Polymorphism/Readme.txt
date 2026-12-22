1. What is polymorphism?
Polymorphism means one name, many forms.
The word "polymorphism" means "many forms", and in programming it refers to methods/functions/operators with 
the same name that can be executed on many objects or classes.
In Python, the same method name can behave differently depending on which object calls it.

For example, imagine you have three types of testers:
- ManualTester
- AutomationTester
- ETLTester
All three have a method called testing(), but each performs different testing activities.

2. Polymorphism using method overriding
Same method is inherieted from parent to child class

3. Polymorphism using a common interface
Python allows you to use different objects through a common method name, even when you don't explicitly use inheritance.

4. Polymorphism using built-in functions
Python's built-in functions can also work differently depending on the object.

Example: len()

print(len("Python"))
print(len([10, 20, 30, 40]))
print(len({"name": "Akshay", "age": 30}))

The same function len() works with strings, lists, and dictionaries.
Another example: + operator.

print(10 + 20)
print("Hello " + "Python")
print([10, 20] + [30, 40])

5. Method overloading in Python
In Java, you can create multiple methods with the same name but different parameter lists.

int add(int a, int b)
int add(int a, int b, int c)

Python does not support traditional method overloading in the same way.
If you define the same method multiple times in a class, the last definition replaces the earlier one.
However, we can achieve similar functionality using default arguments.

class Calculator:

    def addition(self, a, b, c=0):
        return a + b + c


cal = Calculator()

print(cal.addition(10, 20))
print(cal.addition(10, 20, 30))

Here, the third parameter is optional.
We can also use *args to accept a variable number of arguments:

class Calculator:

    def addition(self, *numbers):
        return sum(numbers)


cal = Calculator()

print(cal.addition(10, 20))
print(cal.addition(10, 20, 30))
print(cal.addition(10, 20, 30, 40))

7. Duck Typing
Python doesn't require classes to share a parent class to be used interchangeably. 
If an object implements the required method, it works—"if it walks like a duck and quacks like a duck, it's a duck."

8.Operator Overloading
Operators like + or * behave differently depending on the operand types. 
You can also customize them for your own classes using dunder (magic) methods like __add__.

# Built-in behavior
print(3 + 4)             # 7 (integer addition)
print("Py" + "thon")     # "Python" (string concatenation)

# Custom class behavior
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

v1 = Vector(2, 3)
v2 = Vector(4, 5)
v3 = v1 + v2
print(v3.x, v3.y)        # 6 8

Interview point: Python achieves flexible argument handling using default parameters, *args, 
and other techniques rather than traditional Java-style method overloading.

7. Inheritance vs Polymorphism
Inheritance	                            Polymorphism
Allows code reuse	                    Allows different implementations
Child acquires parent functionality	    Same interface, different behavior
Uses parent-child relationships	        Often uses overriding or duck typing
Example: Tester(Employee)	            Example: different testing() methods

Interview question: What is the difference between *args and **kwargs?
- *args collects variable positional arguments into a tuple.
- **kwargs collects variable keyword arguments into a dictionary.

def employee_details(*args, **kwargs):
    print(args)
    print(kwargs)

employee_details("Akshay", "QA", salary=50000, company="TCS")

