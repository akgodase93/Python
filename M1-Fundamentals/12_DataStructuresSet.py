# Set in Python
# A set is a mutable collection of unique elements.
# It automatically removes duplicate values.

#Set operations
#union(|)
#intersection(&)
#difference(-)

print("\n##1. Create set...")
emp_ids={101,102,103,102,101} #Duplicates will be elimnated automatically. No insertion order maintianed
print("Set: ",emp_ids)
print("Data Type",type(emp_ids))

print("\n##2. Adding element in set")
emp_ids.add(104)
print("Set after adding(104) element: ",emp_ids)

print("\n##2. Remove set element")
emp_ids.remove(102)
print("Set after removing (102) element: ",emp_ids)

print("\n############Set Operartions########")
#A. Union (|)
print("#A. Union (|)")
source_ids = {101, 102, 103, 104}
target_ids = {101, 102, 103, 105}
print("Source: ",source_ids)
print("Target: ",target_ids)
print("Set after Union source and target id's: ",source_ids | target_ids)

#B. Intersection (&) --> Returns common values.
print("\n#B. Intersection (&)")
source_ids = {101, 102, 103, 104}
target_ids = {101, 102, 103, 105}
print("Source: ",source_ids)
print("Target: ",target_ids)
print("Set after Intersection(&) source and target id's: ",source_ids & target_ids)

#C. Difference (-) -->Returns values present in the first set but absent from the second.
print("\n#C. Difference(-)")
print("Source: ",source_ids)
print("Target: ",target_ids)
print("Set after Difference(-) source and target set's: ",source_ids - target_ids)
