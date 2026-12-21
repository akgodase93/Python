print("\n#Exercise 3 – Instance, class and static methods")

#Create a Calculator class with:
#- Instance variable num1 and num2.
#- Instance method addition() returning the sum.
#- Class variable company = "Python Calculator".
#- Class method change_company() to update the company name.
#- Static method multiply(a, b) returning multiplication.
#Create an object and test all three method types.

class Calculator:

    company = "Python Calculator"

    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    # Instance method
    def addition(self):
        return self.num1 + self.num2

    # Class method
    @classmethod
    def change_company(cls, new_company):
        cls.company = new_company

    # Static method
    @staticmethod
    def multiply(a, b):
        return a * b

    def display_details(self):
        print("Num1:", self.num1)
        print("Num2:", self.num2)
        print("Company:", Calculator.company)
        print("Addition:", self.addition())
        print("Multiplication:",
              Calculator.multiply(self.num1, self.num2))


cal = Calculator(10, 20)

print("Before updating company:")
cal.display_details()

print("\nAfter updating company:")

Calculator.change_company("Java Calculator")
cal.display_details()