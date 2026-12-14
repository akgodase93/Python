#Lambda functions. -> small anonymous functions written in a single expression

print("\n#1. normal function")
def square(num):
    return num * num

print(f"Square is: {square(10)}")

print("\n#2. Lambda function")
square=lambda number: number * number
print(f"Square is: {square(10)}")