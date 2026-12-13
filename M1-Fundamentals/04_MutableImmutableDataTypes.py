#Mutable vs Immutable Data Types in Python
# 1. Mutable: Objects whose contents can be modified after creation.
#Example: List, Dictionary, Set, Bytearray, User-defined classes

#Example 1: List
numbers=[10,20,30,40,50]
print("List before modification:",numbers)
#Modifying the list
numbers[2]=35
numbers.append(60)
print("List after modification:",numbers)

#Example 2: Dictionary
employee={
    "name":"Akshay",
    "age":30
}
print("\nDictionary before modification:",employee)
#Modifying the dictionary
employee["age"]=31
employee["city"]="Pune"
print("Dictionary after modification:",employee)

#Example 3: Set
numbers_set={10,20,30,40,50}
print("\nSet before modification:",numbers_set)
#Modifying the set
numbers_set.add(60)
numbers_set.remove(20)
print("Set after modification:",numbers_set)


# 2. Immutable: Objects whose contents cannot be modified after creation.
#Example: int, float, complex, str, tuple, frozenset, boolean, bytes, user-defined classes with __slots__ defined

#Example 1: String
name="Akshay"
print("\nString before modification:",name)
#Modifying the string (creates a new string)
#name[0]= "R" #This will raise an error since strings are immutable
print("String after modification:",name)

#Example 2: Tuple
numbers = (10, 20, 30)
#numbers[0] = 100 #This will raise an error since tuples are immutable
print(numbers)

#Example 3: Integer
age = 30
#age = 31 #This creates a new integer object, but does not modify the original
print("Integer after modification:",age)        

#Example 4: Float
salary = 10000.50
#salary = 12000.75 #This creates a new float object, but does not modify the original
print("Float after modification:",salary)   

#Example 5: Boolean
is_current_employee = True
#is_current_employee = False #This creates a new boolean object, but does not modify the original
print("Boolean after modification:",is_current_employee)    

#Example 6: Bytes
data = b"Hello"
#data[0] = b"H" #This will raise an error since bytes are immutable
print("Bytes after modification:",data) 
