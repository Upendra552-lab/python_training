"""
About 1st class in python, that is 'object' class
"""
print("Writing Employee Class")
print("-"*20)
# ----------------

class Employee:
    pass

print("#"*40, end="\n\n")
#############################

print("Creating 2 objects")
print("-"*20)
# ----------------

e1 = Employee()
# It will create new object in memory location and store reference in e1
e2 = Employee()
# It will create new object in memory location and store reference in e2

print("#"*40, end="\n\n")
#############################

print("DATA present in each BRAND NEW objects")
print("-"*20)
# ----------------

print("DATA present in BRAND NEW CLASS-object 'Employee':", Employee)
print("DATA present in BRAND NEW INSTANCE-object 'e1':", e1)
print("DATA present in BRAND NEW INSTANCE-object 'e2':", e2)

print("#"*40, end="\n\n")
#############################

print("METHODS present in each BRAND NEW objects")
print("-"*20)
# ----------------

print("METHODS present in BRAND NEW CLASS-object 'Employee':", dir(Employee), sep="\n", end="\n\n")
print("METHODS present in BRAND NEW INSTANCE-object 'e1':", dir(e1), sep="\n", end="\n\n")
print("METHODS present in BRAND NEW INSTANCE-object 'e2':", dir(e2), sep="\n", end="\n\n")

print("#"*40, end="\n\n")
#############################

# ----------------
# About 1st class in python, that is 'object' class
# ----------------
# - 'object' class is having basic methods required for each and every methods
#   like __new__ : constructor
#   __init__ : which is initializer
#
# - whenever we create new class, internally, automatically, whatever there in
#   'object' class will come to each and every class which we create. This is also
#   called as INHERITANCE where all the classes are inherited from 'object' class
#############################