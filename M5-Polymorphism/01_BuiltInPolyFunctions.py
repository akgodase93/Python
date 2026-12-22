#1.Python's built-in functions can also work differently depending on the object.

print("Length of string(no of characters):",len("Hello"))          # 5 (characters in a string)
print("items in a list: ",len([10, 20, 30]))     # 3 (items in a list)
print("keys in a dictionary: ",len({"a": 1, "b": 2})) # 2 (keys in a dictionary)

print(len("Python"))
print(len([10, 20, 30, 40]))
print(len({"name": "Akshay", "age": 30}))