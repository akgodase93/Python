#String is a sequence of characters enclosed within single quotes (' '), 
#double quotes (" "), or triple quotes (''' ''')

#String Operations in Python
#1. String Concatenation -> String concatenation allows you to combine two or more strings 
# into a single string using the + operator.
first_name="Akshay"
last_name="Godase"
full_name=first_name+" "+last_name
print("Full Name:",full_name)

#2. String Repetition -> String repetition allows you to create a new string by repeating an 
# existing string a specified number of times.
greeting="Hello! "
repeated_greeting=greeting*3
print("Repeated Greeting:",repeated_greeting)  

#3. String Indexing -> String indexing allows you to access individual characters in a string using 
# their position (index).
name="Akshay"
print("First Character:",name[0]) #Accessing first character
print("Last Character:",name[-1]) #Accessing last character 

#4. String Slicing -> String slicing allows you to extract a portion of a string by specifying a range of indices. 
# The syntax for slicing is string[start:end], where start is the index of the first character to include, 
# and end is the index of the first character to exclude.

name="Akshay"
print("First 3 Characters:",name[0:3]) #Accessing first 3 characters
print("Last 3 Characters:",name[-3:]) #Accessing last 3 characters
print("Characters from index 1 to 4:",name[1:5]) #Accessing characters from index 1 to 4

#5. String Length -> The length of a string can be obtained using the len() function, 
# which returns the number of characters in the string.
name="Akshay"
print("Length of the name:",len(name)) #Getting the length of the string        

#6. String Methods
name="Akshay is learning Python"
print("Uppercase:",name.upper()) #Converting to uppercase
print("Lowercase:",name.lower()) #Converting to lowercase
print("Title Case:",name.title()) #Converting to title case

#7. String Formatting -> String formatting allows you to create strings with 
# placeholders that can be replaced with values at runtime. There are several ways to format strings in Python, including the format() method and f-strings (formatted string literals).
name="Akshay"
age=30
experience=8
formatted_string="My name is {}. I am {} years old and have {} years of experience.".format(name, age, experience)
print("Formatted String:",formatted_string)

#8. f-Strings (Python 3.6+) -> f-strings provide a way to embed expressions 
# inside string literals, using curly braces {}.
name="Akshay"
age=30
experience=8
f_string=f"My name is {name}. I am {age} years old and have {experience} years of experience."
print("f-String:",f_string)

#9. String Membership -> You can check if a substring exists within a string using the in operator.
name="Akshay is learning Python"
print("name:",name)
print("Is 'learning' in the name?", "learning" in name) #Checking if 'learning' is in the name
print("Is 'Java' in the name?", "Java" in name) #Checking if 'Java' is in the name  

#10. String Immutability -> Strings in Python are immutable, meaning that once a string is created,
# its contents cannot be changed. Any operation that modifies a string will create a new string object
name="Akshay"
print("Original Name:",name)
#name[0]="R" #This will raise an error since strings are immutable      

#11. String Escape Sequences -> Escape sequences are special characters that are used to represent certain characters in a string.
#Common escape sequences include:
#\n - Newline
#\t - Tab
#\\ - Backslash     

#12. String Comparison -> You can compare strings using comparison operators such as ==, !=, <, >, <=, >=.
name1="Akshay"
name2="Akshay"
print("name1:",name1)
print("name2:",name2)
print("Are name1 and name2 equal?", name1==name2) #Checking if name1 and name2 are equal

#13. String Stripping -> The strip() method removes leading and trailing whitespace from a string.
name="   Akshay   "
print("Original Name:",name)
print("Stripped Name:",name.strip()) #Removing leading and trailing whitespace  

#14. String Replacement -> The replace() method allows you to replace occurrences of a
#    substring with another substring.
name="Akshay is learning Python"
print("Original Name:",name)
print("Replaced Name:",name.replace("Python","Java")) #Replacing 'Python' with 'Java'

#15. String Splitting -> The split() method allows you to split a string into a list of 
# substrings based on a specified delimiter.
name="Akshay is learning Python"
print("Original Name:",name)
print("Split Name:",name.split(" ")) #Splitting the string by space 

#16. String Joining -> The join() method allows you to join a list of strings into a single string, using a specified delimiter.
words=["Akshay","is","learning","Python"]
print("Words List:",words)
print("Joined String:", " ".join(words)) #Joining the list of words with space as delimiter     

#17. String Searching -> The find() method allows you to search for a substring within 
# a string and returns the index of the first occurrence of the substring. 
# If the substring is not found, it returns -1.
name="Akshay is learning Python"
print("Original Name:",name)
print("Index of 'learning':",name.find("learning")) #Finding the index of 'learning'
print("Index of 'Java':",name.find("Java")) #Finding the index of 'Java' (not found, returns -1)    

#18. String Startswith and Endswith -> The startswith() and endswith() methods allow you to check 
# if a string starts or ends with a specified substring.
name="Akshay is learning Python"
print("Original Name:",name)
print("Does the name start with 'Akshay'?", name.startswith("Akshay")) #Checking if the name starts with 'Akshay'
print("Does the name end with 'Python'?", name.endswith("Python")) #Checking if the name ends with 'Python' 

#19. String Count -> The count() method allows you to count the number of occurrences of a substring within a string.
name="Akshay is learning Python. Akshay is a good student."
print("Original Name:",name)
print("Count of 'Akshay':",name.count("Akshay")) #Counting the occurrences of 'Akshay'      

#20. String Formatting with % Operator -> The % operator allows you to format strings using placeholders and values.
name="Akshay"
age=30
experience=8
formatted_string="My name is %s. I am %d years old and have %d years of experience." % (name, age, experience) 
#here %s is a placeholder for a string, %d is a placeholder for an integer 
#what will be place holder for float? %f is a placeholder for a float
#what will be place holder for boolean? %s is a placeholder for a boolean
#what will be place holder for character? %c is a placeholder for a character
#whar will be place holder for octal? %o is a placeholder for octal
print("Formatted String with % Operator:",formatted_string) 

#21. String Formatting with format() Method -> The format() method allows you to format strings using placeholders 
# and values.
formatted_string="My name is {0}. I am {1} years old and have {2} years of experience.".format(name, age, experience)
print("Formatted String with format() Method:",formatted_string) 

#22. String Formatting with f-Strings (Python 3.6+) -> f-strings provide a way to embed expressions inside string literals, using curly braces {}.
f_string=f"My name is {name}. I am {age} years old and have {experience} years of experience."
print("f-String:",f_string) 
