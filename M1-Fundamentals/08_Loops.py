#Loops in Python
#A loop allows you to execute a block of code repeatedly.

#Python provides two primary types of loops:
#1. for loop --> The for loop is used to iterate over a sequence (such as a list, tuple, string, or range) 
# and execute a block of code for each item in the sequence.
#2. while loop --> The while loop is used to execute a block of code repeatedly as long as a specified condition is true.

#5. Difference between for and while loops
#   For loop	                                While loop
#   Used to iterate over sequences	                Used while a condition is True
#   Common when iteration count is known	        Common when iteration count is condition-dependent
#   Automatically gets the next item	            You usually manage the condition yourself
#   Example: Iterate over employee list	            Example: Retry API until success


#1. for loop

print("----for loop----")
print("Example 1: Iterating over a list")
#Example 1: Iterating over a list
numbers = [10, 20, 30, 40, 50]
for num in numbers:
    print(num)

#Example 2: Iterating over a string
print("\nExample 2: Iterating over a string")
name = "Akshay"
for char in name:   
    print(char) 

#Example 3: Print numbers using range()
print("\nExample 3: Print numbers using range()")
for i in range(5):
    print(i)

#Example 4: Print employee names
print("\nExample 4: Print string list")
employees = ["Akshay", "Rahul", "Amit", "Priya"]

for employee in employees:
    print(employee)

# Understanding range() 
#range() is commonly used with for loops. It generates a sequence of integers.

#There are three common ways to use it.
#Syntax	            Meaning     	            Generated values
#range(5)	        Start 0, stop 5	            0, 1, 2, 3, 4
#range(1, 6)	    Start 1, stop 6	            1, 2, 3, 4, 5
#range(1, 10, 2)	Start 1, stop 10, step 2	1, 3, 5, 7, 9

print("\nIncrement loop by 1 steps till 6")
for i in range(1, 6):
    print(i)

print("\nIncrement loop by 2 steps till 10")
for i in range(1, 10, 2):
    print(i)

#2 while loop --> A while loop executes repeatedly as long as its condition remains True 

print("\n---- While Loop----")
i = 1

while i <= 5:
    print(i)
    i = i + 1

#Nested loops: A nested loop means one loop inside another loop.
print("\nNested loops")
for i in range(1,5):
    for j in range(1,4):
        print("i: ",i,"j: ", j)
