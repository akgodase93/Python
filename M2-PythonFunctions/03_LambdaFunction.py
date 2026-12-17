#Lambda functions. -> small anonymous functions written in a single expression

#Lambda syntax
#lambda arguments: expression

#Component	    Meaning
#lambda	        Keyword used to create a lambda function
#arguments	    Input parameters
#:	            Separates parameters and expression
#expression	    Single expression to evaluate and return


#Important: A lambda function returns its expression automatically. You don't write return inside it.

print("\n#Normal python function")
def square(num):
    return num * num

print(f"Square is: {square(10)}")

#Lambda with one argument
print("\n#Lambda function")
square=lambda number: number * number
print(f"Square is: {square(10)}")

print("\n#Lambda with multiple arguments")
multiply = lambda a, b: a * b

print(multiply(5, 4))
print(multiply(10, 3))

print("\n#Lambda with conditional expressions")
check_number = lambda number: "Even" if number % 2 == 0 else "Odd"

print(check_number(10))
print(check_number(7))

print("\n#Lambda with map()")
#map() applies a function to every item in an iterable, such as a list.
#Example: Convert employee names to uppercase.

employees=["Akshay","Reshma","Amit","Priya"]
result=map(lambda name:name.upper(), employees)
print(list(result))


print("\n#Lambda with filter()")
#filter() selects items from an iterable based on a condition.

numbers=[10,23,30,43,50,57]
result = filter(lambda number: number % 2 != 0, numbers)
print(list(result))

numbers = [10, 15, 20, 25, 30, 35]
result = filter(lambda number: number % 2 == 0, numbers)
print(list(result))

print("\n Lambda with sorted()")

employees=[
    {"name": "Rahul", "salary": 50000},
    {"name": "Priya", "salary": 60000},
    {"name": "Tom", "salary": 55000}
    ]

result=sorted(employees, key=lambda emp:emp["salary"], reverse=True)

print(list(result))