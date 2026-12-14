#In Python, the four fundamental built-in data structures are:
#1. List
#2. Tuple
#3. Set
#4. Dictionary

#1. List --> an ordered collection 
# you can change. 
# It allows duplicates. 
# Example: ["apple", "banana", "apple"]

#2. Tuple —-> an ordered collection 
# you generally don’t change after creating it. 
# It allows duplicates. 
# Example: ("red", "green", "blue")

#3. Set — an unordered collection 
# unique values. 
# Example: {"apple", "banana"}

#4. Dictionary — a collection of key–value pairs. 
# Keys are unique, and each key maps to a value. 
# Example: {"name": "Asha", "age": 20}

#Overview of Python data structures
#------------------------------------------------------------------------------------------
#Feature	|List   	|    Tuple	 |   Set	               |     Dictionary           |
#-----------------------------------------------------------------------------------------|
#Syntax	    |[] 	    |    ()	     |   {} 	               |    {key: value}          |
#Ordered	|Yes	    |    Yes	 |   No guaranteed order   |    Yes (insertion order) |
#Mutable	|Yes	    |    No	     |   Yes	               |    Yes                   | 
#Duplicates	|Allowed	|    Allowed |   Not allowed	       |    Keys must be unique   |
#Indexing	|Yes	    |    Yes	 |   No	                   |    No.Access by key      |
#------------------------------------------------------------------------------------------

#methods:
#Method	    Purpose
#append()	Add one element at the end
#extend()	Add multiple elements
#insert()	Insert at a particular index
#remove()	Remove a matching value
#pop()	    Remove and return an element
#clear()    Remove all elements
#sort()	    Sort the list
#reverse()	Reverse the list
#count()    Count occurrences
#index()    Find an element's index

print("\n1. List---------------")
employees=["Akshay", "Priya", "Raj", "Rani"]
print("employees: ",employees)
print(type(employees))

print("\n##Accessing list emelements...")
print("Zero index element: ", employees[0]) # 0 index element
print("first index element:", employees[1]) # first index element
print("last index element:", employees[-1]) #last index element= -1

print("\n##Update list elements...")
employees[1]="Annu"
print("employees: ",employees)

print("\n## Add elements...")
#add one element
employees.append("Ruhi");
print("\nList after adding one element... \n employees: ",employees)


#add multiple elements
employees.extend(["Mangesh", "Diya", "Maya"])
print("\nList after adding multiple elements...\nemployees: ",employees)

#Insert at spesific position
employees.insert(2,"Raya")
print("\nList after adding elemet at specific position(2nd Index i.e 3rd Position)... \nemployees: ",employees)

print("\n## Remove elements...")
employees.remove("Mangesh");
print("List after removing elemet('Mangesh')... \nemployees: ",employees)

print("\n## Reverse list")
employees.reverse()
print("Reversed List:", employees)

print("\n## count of specific element occurences in list")
print("Count: ",employees.count("Akshay"))

print("\n## Index of an specific element in list")
print("Index of 'Annu': ",employees.index("Annu")) 

print("\n## sort list")
employees.sort() # sorts the list alphabetically
print("Sorted list: ",employees)

print("\n## pop element from list")
print("opped element:",employees.pop()) #removes element from the list 
print("List  after popping element: ",employees)

print("\nLoop through the list...")

for employee in employees:
    print(employee.upper())

print("\n## Clear the list") 
employees.clear(); # clear all the elements from the list
print("List  after clearing all the elements: ",employees)

