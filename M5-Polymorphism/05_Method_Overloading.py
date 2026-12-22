#5. Method Overloading
#If you define two methods with the same name in a Python class, the second one overwrites the first. 
#To achieve a similar effect, Python uses default arguments, *args, or functools.singledispatch.

print("#Example 1")
class Calculator:
    def addition(self, a,b=0,c=0):
        return a+b+c

    def add(self,*numbers):
        return sum(numbers)
    
cal=Calculator()
print("1 Parameter Addition:",cal.addition(10))
print("2 Parameter Addition:",cal.addition(10,20))
print("3 Parameter Addition:",cal.addition(10,20,30))

print("\n#Example 2: We can also use *args to accept a variable number of arguments:")

print("Addition using variable no of arguments(here 5 *args): ",cal.add(10,10,10,10,10))
