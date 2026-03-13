"""
Frozenset:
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
#       so we need to use  clas name 'frozenset' to create objects
#############################

print("Frozenset PART-1:")
print("how to store values?")
print("-"*20)
# ----------------


my_fs = frozenset([10, 10, 10, "Java" , "Java", "Python" ,"Python" ])
print(my_fs)

print("#"*40, end="\n\n")
#############################

# ----------------
# Indexing
# ----------------
# - Since we don't have index to each element in frozen set,
#   we can convert to other type like list/tuple to get index number
# Example:
# my_list = list(my_fs)
#############################

print("Frozenset PART-2:")
print("METHODS present inside 'frozenset''")
print("-"*20)
# ----------------

print(dir(frozenset))
# OR
print(dir(my_fs))

print("#"*40, end="\n\n")
#############################

print("Frozenset PART-3:")
print("union, intersection, difference methods")
print("-"*20)
# ----------------

java_course_candidates = frozenset(["emp-1", "emp-2", "emp-3", "emp-4"])
python_course_candidates = frozenset(["emp-3", "emp-4", "emp-5", "emp-6"])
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