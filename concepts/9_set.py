"""
set:
        - We have option to store multiple values like list of employee names
        - We can store UNIQUE values
        - NO index number to each value
        - unordered collection of values
"""

# ----------------
# Shortcuts
# ----------------
# - Numbers: We can directly assign to variables
# - strings: we will use quotes (' ')
# - tuple: we will use ()
# - list: we will use []
# - dictionary: we will use {}
# - set: we will use {}
# - frozenset: we DON'T have shortcut,
#       so we need to use  class name 'frozenset' to create objects
#############################

print("set PART-1:")
print("how to store values?")
print("-"*20)
# ----------------

my_set = {10, 10, 10, "Java" , "Java", "Python" ,"Python"}
print(my_set)
# OR
my_set = set([10, 10, 10, "Java" , "Java", "Python" ,"Python" ])
print(my_set)

print("#"*40, end="\n\n")
#############################

# ----------------
# Indexing
# ----------------
# - Since we don't have index to each element in set,
#   we can convert to other type like list/tuple to get index number
# Example:
# my_list = list(my_set)
#############################

print("set PART-2:")
print("METHODS present inside 'set''")
print("-"*20)
# ----------------

print(dir(set))
# OR
print(dir(my_set))

print("#"*40, end="\n\n")
#############################

print("set PART-3:")
print("union, intersection, difference methods")
print("-"*20)
# ----------------

java_course_candidates = set(["emp-1", "emp-2", "emp-3", "emp-4"])
python_course_candidates = set(["emp-3", "emp-4", "emp-5", "emp-6"])
print("java_course_candidates:", java_course_candidates, end="\n\n")
print("python_course_candidates:", python_course_candidates, end="\n\n")


# union: all employes
all_employees = java_course_candidates.union(python_course_candidates)
print("all_employees:", all_employees, end="\n\n")

# and: It should present in both
enrolled_for_both = java_course_candidates.intersection(python_course_candidates)
print("enrolled_for_both:", enrolled_for_both, end="\n\n")

# difference method
enrolled_for_only_java = java_course_candidates.difference(python_course_candidates)
print("enrolled_for_only_java:", enrolled_for_only_java, end="\n\n")

print("#"*40, end="\n\n")
#############################

print("set PART-4:")
print("ADD/REMOVE/UPDATE")
print("-"*20)
# ----------------

java_course_candidates = set(["emp-1", "emp-2", "emp-3", "emp-4"])
print("java_course_candidates:", java_course_candidates, end="\n\n")

# ADD
java_course_candidates.add("emp-5")
print("java_course_candidates after adding 'emp-5':", java_course_candidates, end="\n\n")

# Update
another_course_candidates = set(["emp-1", "emp-2", "emp-30", "emp-40"])
print("another_course_candidates:", another_course_candidates, end="\n\n")

java_course_candidates.update(another_course_candidates)
print("java_course_candidates after update:", java_course_candidates, end="\n\n")

# Remove
java_course_candidates.remove("emp-3")
print("java_course_candidates after remove emp-3:", java_course_candidates, end="\n\n")

print("#"*40, end="\n\n")
#############################