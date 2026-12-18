print("#Exercise 1 – Lambda addition")
#Create a lambda function that accepts two numbers and returns their addition. Test with 10 and 20.

addition=lambda a,b: a+b
result=addition(10,20)
print("Addition is: ",result)

print("\n#Exercise 2 – Even number filter")
#Given numbers = [10, 15, 20, 25, 30, 35, 40], use filter() and lambda to extract even numbers.

numbers = [10, 15, 20, 25, 30, 35, 40]
result=filter(lambda number: number % 2 == 0, numbers)
print(list(result))

print("#Exercise 3 – Employee name transformation")
#Given employees = ['akshay', 'rahul', 'priya', 'amit'], use map() and lambda to convert all names to uppercase.

employees = ['akshay', 'rahul', 'priya', 'amit']
result=map(lambda name:name.upper(),employees)
print(list(result))

print("\n#Exercise 4 – Salary analysis")
#Given salaries = [25000, 45000, 30000, 60000, 20000], find the total, average, highest, and lowest salary using built-in functions.

salaries = [25000, 45000, 30000, 60000, 20000]

total = sum(salaries)
count = len(salaries)
average = total / count

lowest = min(salaries)
highest = max(salaries)

print("Total salary:", total)
print("Employee count:", count)
print("Average salary:", average)
print("Lowest salary:", lowest)
print("Highest salary:", highest)


print("\n#Exercise 5 – Sort employees")
#Create a list of employee dictionaries with name and salary. Use sorted() and lambda to sort employees by salary in descending order.

employees=[
    {"name":"Ram", "salary":1000.00},
    {"name":"Sita", "salary":1200.00},
    {"name":"Laxman", "salary":900.00}
]
result=sorted(employees, key=lambda emp:emp["salary"], reverse=True)
print(list(result)
      )
print("\n#Exercise 6 – ETL count validation")
#Use len() to calculate source and target record counts. 
#Write a function that identifies PASS, missing records, or extra records.

source_list = [100, 200, 300, 400] 
target_list = [100, 200, 350, 400]

source=len(source_list)
target=len(target_list)

def count_validation(source,target):

    if source>target:
        print("Missing records...")
    elif source<target:
        print("Extra records...")
    else:
        print("Pass. Count match")

count_validation(source,target)

print("\n#Exercise 7 – Source-target comparison")
#Given source = [100, 200, 300, 400] and target = [100, 200, 350, 400], use zip() to identify mismatched values. Also check list lengths.

source = [100, 200, 300, 400]
target = [100, 200, 350, 400]

source_count = len(source)
target_count = len(target)

if source_count != target_count:
    print("Source and target counts do not match")
    print("Missing/extra count:", abs(source_count - target_count))

else:
    for index, (src, tgt) in enumerate(zip(source, target), start=1):

        if src == tgt:
            print(f"Record {index}: MATCH | {src} = {tgt}")
        else:
            print(f"Record {index}: MISMATCH | Source: {src}, Target: {tgt}")


print("\n#Exercise 8 – Combined QA challenge")
#Create employee dictionaries. Use map() to extract salaries, filter() to find salaries above 30000, 
#sorted() to sort employees, and max() to find the highest salary.

employees = [
    {"id": 101, "name": "Akshay", "salary": 45000},
    {"id": 102, "name": "Rahul", "salary": 25000},
    {"id": 103, "name": "Priya", "salary": 55000},
    {"id": 104, "name": "Amit", "salary": 35000}
]

# 1. Total employees
print("Total Employees:", len(employees))

# 2. Extract salaries using map()
salaries = list(map(lambda emp: emp["salary"], employees))

# 3. Total and average salary
total_salary = sum(salaries)
average_salary = total_salary / len(salaries)

print("Total Salary:", total_salary)
print("Average Salary:", average_salary)

# 4. Filter employees earning above 30000
high_salary = list(
    filter(lambda emp: emp["salary"] > 30000, employees)
)

print("High Salary Employees:", high_salary)

# 5. Sort employees by salary in descending order
sorted_employees = sorted(
    employees,
    key=lambda emp: emp["salary"],
    reverse=True
)

print("Sorted Employees:", sorted_employees)

# 6. Highest salary
print("Highest Salary:", max(salaries))