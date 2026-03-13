"""
Tuple:
        - We have option to store multiple values like list of employee names
        - We can store DUPLICATE values
        - Automatically, index number will be assigned to each value

NOTE: indexing is same as strings. So, here also all 4 things works
"""

print("Tuple PART-1")
print("How to store multiple values like list of employee names")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "emp-1", "emp-2", ("comp-1", "comp-2"))
print("my_tuple:", my_tuple, end="\n\n")

print("#"*40, end="\n\n")
#############################

print("Tuple PART-2")
print("Access individual values")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "emp-1", "emp-2", ("comp-1", "comp-2"))
print("my_tuple:", my_tuple, end="\n\n")

print("0th value:", my_tuple[0])
print("1st value:", my_tuple[1])
print("2nd value:", my_tuple[2])
print("3rd value:", my_tuple[3])
print("4th value:", my_tuple[4], end="\n\n")

print("#"*40, end="\n\n")
#############################


print("Tuple PART-3")
print("Accessing nested tuple")
print("-"*20)
# ----------------

my_tuple = (10, 12.5, "emp-1", "emp-2", ("comp-1", "comp-2"))
print("my_tuple:", my_tuple, end="\n\n")

print("Nested tuple:", my_tuple[-1]) # ("comp-1", "comp-2")
print("1st value in Nested tuple:", my_tuple[-1][0]) # "comp-1"

print("3rd character present in 1st company name:", my_tuple[-1][0][2]) # "comp-1"

print("#"*40, end="\n\n")
#############################

print("Tuple PART-4")
print("METHODS present inside 'tuple' class")
print("-"*20)
# ----------------

print(dir(tuple))
# OR
print(dir(my_tuple))

print("#"*40, end="\n\n")
#############################

print("Tuple PART-5")
print("trying 'count' and 'index' method")
print("-"*20)
# ----------------

my_tuple = ("emp-1", "emp-2", "emp-1", "emp-2")
print("my_tuple:", my_tuple, end="\n\n")

count_of_emp_1 = my_tuple.count("emp-1") # 2
print("count_of_emp_1:", count_of_emp_1)

index_of_emp_1 = my_tuple.index("emp-1")
print("index_of_emp-1:", index_of_emp_1)

print("#"*40, end="\n\n")
#############################