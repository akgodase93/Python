# Operators are special symbols or keywords used to perform operations on variables and values
# Python operators are classified into 7 major categories.

#Category	        Operators
#1. Arithmetic	    + - * / % // **
#2. Comparison	    == != > < >= <=
#3. Logical	        and or not
#4. Assignment	    = += -= *= /= %= //= **=
#5. Membership	    in, not in
#6. Identity	    is, is not
#7. Bitwise	        & \| ^ ~ << >>

#1. Arithmetic Operators --> Arithmetic operators are used to perform mathematical operations such as addition, 
# subtraction, multiplication, division, and modulus.

print("1.Arithmetic Operators")
a=10
b=3
print("a:", a)
print("b:", b)

print("Addition:", a + b) #Addition
print("Subtraction:", a - b) #Subtraction
print("Multiplication:", a * b) #Multiplication
print("Division:", a / b) #Division
print("Modulus:", a % b) #Modulus   
print("Exponentiation:", a ** b) #Exponentiation 
print("Floor Division:", a // b) #Floor Division


#2. Comparison Operators --> Comparison operators are used to compare two values and 
# return a boolean result (True or False).

print("\n2. Comparison Operators")
x=10
y=20
print("x:", x)
print("y:", y)

print("Equal to:", x == y) #Equal to
print("Not equal to:", x != y) #Not equal to
print("Greater than:", x > y) #Greater than
print("Less than:", x < y) #Less than
print("Greater than or equal to:", x >= y) #Greater than or equal to
print("Less than or equal to:", x <= y) #Less than or equal to

#3. Logical Operators --> Logical operators are used to combine conditional statements and 
# return a boolean result (True or False).

print("\n3. Logical Operators")

#cond1=True     True        False       False
#cond2=True     False       True        False
#AND=True       False       False       False
#OR=True        True        True        False


# Logical AND operator (and) returns True if both conditions are True, otherwise returns False.
a=10
b=20
print("a:", a)
print("b:", b)
print("Logical AND: a < 15 and b > 15:", a < 15 and b > 15) #True  

# Logical OR operator (or) returns True if at least one condition is True, otherwise returns False.
print("Logical OR: a < 15 or b > 25:", a < 15 or b > 25) #True

# Logical NOT operator (not) returns True if the condition is False, otherwise returns False.
print("Logical NOT: not(a < 15):", not(a < 15)) #False       

#4. Assignment Operators --> Assignment operators are used to assign values to variables.
print("\n4. Assignment Operators")
# = is the assignment operator which is used to assign a value to a variable.
x=10
print("x:", x)

#+= is the addition assignment operator which is used to add a value to a variable and assign the result to 
# the same variable.
x+=5 #x=x+5
print("x+=5:", x)

#-= is the subtraction assignment operator which is used to subtract a value from a variable and assign the result to 
# the same variable.
x-=3 #x=x-3
print("x-=3:", x)   

#*= is the multiplication assignment operator which is used to multiply a variable by a value and assign the result to 
# the same variable.
x*=2 #x=x*2
print("x*=2:", x)

#/= is the division assignment operator which is used to divide a variable by a value and assign the result to 
# the same variable.
x/=4 #x=x/4
print("x/=4:", x)

#%= is the modulus assignment operator which is used to get the remainder of a variable divided by a value and assign the result to 
# the same variable.
x%=3 #x=x%3
print("x%=3:", x)   

#5. Identity Operators --> Identity operators are used to compare the memory locations of two objects and
# return a boolean result (True or False).

#is
#is not

#Operator	Checks
#==	        Whether values are equal
#is	        Whether both variables refer to the same object

print("\n5. Identity Operators")
a = [10, 20, 30]
b = a
c = [10, 20, 30]

print("a:", a)
print("b:", b)
print("c:", c)

#is operator returns True if both variables point to the same object in memory, otherwise returns False
print(a is b)      # True
print(a is c)      # False
print(a == c)      # True

#is not operator returns True if both variables do not point to the same object in memory, otherwise returns False
print(a is not c)  # True

#6. Membership Operators --> Membership operators are used to test whether a value or variable is found in a sequence
# (such as a string, list, tuple, set, or dictionary) and return a boolean result (True or False).

#in
#not in

print("\n6. Membership Operators")
languages = ["Python", "Java", "SQL"]

print("languages:", languages)
print("Python in languages:", "Python" in languages)      # True
print("C++ in languages:", "C++" in languages)         # False
print("C++ not in languages:", "C++" not in languages)    # True

#7. Bitwise Operators --> Bitwise operators are used to perform bit-level operations on binary numbers.    
#AND (&), OR (|), XOR (^), NOT (~), Left Shift (<<), Right Shift (>>)

print("\n7. Bitwise Operators")
a = 10  # 1010 in binary 
b = 4   # 0100 in binary
print("a:", a)  
print("b:", b)  

print("Bitwise AND (a & b):", a & b)  # 0000 in binary, which is 0 in decimal
print("Bitwise OR (a | b):", a | b)   # 1110 in binary, which is 14 in decimal
print("Bitwise XOR (a ^ b):", a ^ b)  # 1110 in binary, which is 14 in decimal
print("Bitwise NOT (~a):", ~a)         # 0101 in binary, which is -11 in decimal    
print("Left Shift (a << 1):", a << 1) # 10100 in binary, which is 20 in decimal
print("Right Shift (a >> 1):", a >> 1) # 0101 in binary, which is 5 in decimal

