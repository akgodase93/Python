print("\n#Exercise 3")

#Create a Calculator class.

#Requirements:
#- Method addition() should accept two or more numbers.
#- Use *args.
#- Return the sum using sum().
#- Test with 2, 3, and 4 numbers.
#Expected output:
        #Addition of 2 numbers: 30
        #Addition of 3 numbers: 60
        #Addition of 4 numbers: 100

class Calculator:
    def addition(self,*numbers):
        return sum(numbers)

calculator=Calculator()
print("Addition of 2 numbers:",calculator.addition(10,20))
print("Addition of 3 numbers:",calculator.addition(10,20,30))
print("Addition of 4 numbers:",calculator.addition(10,20,30,40))