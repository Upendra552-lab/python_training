"""
How to create objects?
- Using class

In this section, we will learn
1. class object
2. instance object
"""

print("Writing Employee Class")
print("-"*20)
# ----------------

class Employee:
    pass

print("#"*40, end="\n\n")
#############################

# ----------------
# About 'pass' keyword
# ----------------
# - 'pass' keyword is dummy keyword
# - if we execute 'pass' keyword then nothing will happen
# - Use 'pass' keyword to keep any block empty like if-block, for-block, etc
#############################

# ----------------
# About empty class 'Employee'
# ----------------
# - 'Employee' class is empty class, but it is valid class
# - valid class means
#       -- We can create objects using this class
#       -- We can store DATA inside each object
#       -- BUT no methods because it is empty class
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

# ----------------
# Total we have 3 objects
# ----------------
# CLASS OBJECT: by default, one object is getting created in the name of class name 'Employee'
# INSTANCE OBJECTS: which we are creating, Here e1 & e2
#############################