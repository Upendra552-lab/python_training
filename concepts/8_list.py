"""
list:
        - We have option to store multiple values like list of employee names
        - We can store DUPLICATE values
        - Automatically, index number will be assigned to each value

NOTE: indexing is same as strings. So, here also all 4 things works
"""

print("list PART-1")
print("How to store multiple values like list of employee names")
print("-"*20)
# ----------------

my_list = [10, 12.5, "emp-1", "emp-2", ("comp-1", "comp-2")]
print("my_list:", my_list, end="\n\n")

print("#"*40, end="\n\n")
#############################

print("list PART-2")
print("Access individual values")
print("-"*20)
# ----------------

my_list = [10, 12.5, "emp-1", "emp-2", ("comp-1", "comp-2")]
print("my_list:", my_list, end="\n\n")

print("0th value:", my_list[0])
print("1st value:", my_list[1])
print("2nd value:", my_list[2])
print("3rd value:", my_list[3])
print("4th value:", my_list[4], end="\n\n")

print("#"*40, end="\n\n")
#############################


print("list PART-3")
print("Accessing nested tuple")
print("-"*20)
# ----------------

my_list = [10, 12.5, "emp-1", "emp-2", ("comp-1", "comp-2")]
print("my_list:", my_list, end="\n\n")

print("Nested list:", my_list[-1]) # ("comp-1", "comp-2")
print("1st value in Nested list:", my_list[-1][0]) # "comp-1"
print("3rd character present in 1st company name:", my_list[-1][0][2]) # "m"

print("#"*40, end="\n\n")
#############################


print("list PART-4")
print("METHODS present inside 'list' class")
print("-"*20)
# ----------------

print(dir(list))
# OR
print(dir(my_list))

print("#"*40, end="\n\n")
#############################

print("list PART-5")
print("trying 'count' and 'index' method")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-1", "emp-2"]
print("my_list:", my_list, end="\n\n")

count_of_emp_1 = my_list.count("emp-1") # 2
print("count_of_emp_1:", count_of_emp_1)

index_of_emp_1 = my_list.index("emp-1")
print("index_of_emp-1:", index_of_emp_1)

print("#"*40, end="\n\n")
#############################

print("list PART-6")
print("ADD/REMOVE/UPDATE")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4"]
print("my_list:", my_list, end="\n\n")

# ADD
my_list.append("emp-5")
print("my_list after appending 'emp-5':", my_list, end="\n\n")

# Update
my_list[1] = "emp-200"
print("my_list after updating 'emp-2' with 'emp-200':", my_list, end="\n\n")

my_list.pop(2)
print("my_list after removing 'emp-3':", my_list, end="\n\n")

print("#"*40, end="\n\n")
#############################