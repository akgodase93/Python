#Tuple in Python
#A tuple is an ordered, immutable collection that allows duplicate values.

print("#1.Create a tuple")
database_config=("localhost",5432,"employee_db","employee_table")
print("database_config: ",database_config)
print("Data Type: ", type(database_config))

print("\n#2. Access tuple elements")
print("first element(0th index): ",database_config[0])
print("second element(1st index): ", database_config[1])
print("last element(nth index): ", database_config[-1])

print("\n3. Tuples are immutable") # we cant update tuple element values
employees = ("Akshay", "Rahul", "Amit")
#employees[1] = "Rohit" #throw an TypeError
print(employees)

print("\nTuple with one element(with comma)")
single_value=(100,) #Data Type will be tupple
print("single_value(100,): ",single_value)
print(type(single_value))

print("\nTuple with one element(without comma)")
single_value=(100) #Data Type will be Int
print("single_value(100): ",single_value)
print(type(single_value))

