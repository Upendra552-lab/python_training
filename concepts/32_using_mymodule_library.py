"""
In this program, we are accessing
- all variables
- all functions
- all classes
present in mymodule library
"""

"""
2 ways to access
1-way: using 'import-statement'
2-way: using 'from-import statement'
"""

print("1-way: using 'import-statement'")
print("-"*20)
# ----------------

import mymodule

print("Course :", mymodule.course)

add_result = mymodule.my_add_function(10, 20)
print("add_result =", add_result, end="\n\n")

e1 = mymodule.Employee("emp-1", 20000)
print("Employee 1 Details:", e1.get_details())

print("#"*40, end="\n\n")
#############################

print("2-way: using 'from-import statement'")
print("-"*20)
# ----------------

from mymodule import course, my_add_function, Employee

print("Course :", course)

add_result = my_add_function(10, 20)
print("add_result =", add_result, end="\n\n")

e1 = Employee("emp-1", 20000)
print("Employee 1 Details:", e1.get_details())

print("#"*40, end="\n\n")
#############################


print("WITH SHORT NAME: 1-way: using 'import-statement'")
print("-"*20)
# ----------------

import mymodule as mm

print("Course :", mm.course)

add_result = mm.my_add_function(10, 20)
print("add_result =", add_result, end="\n\n")

e1 = mm.Employee("emp-1", 20000)
print("Employee 1 Details:", e1.get_details())

print("#"*40, end="\n\n")
#############################

print("WITH SHORT NAME: 2-way: using 'from-import statement'")
print("-"*20)
# ----------------

from mymodule import course as c, my_add_function as af, Employee as E

print("Course :", c)

add_result = af(10, 20)
print("add_result =", add_result, end="\n\n")

e1 = E("emp-1", 20000)
print("Employee 1 Details:", e1.get_details())

print("#"*40, end="\n\n")
#############################