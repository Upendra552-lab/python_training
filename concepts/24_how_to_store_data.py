"""
How to store data inside each object

In this section, 2 terminologies
1. Class Variables
2. Instance Variables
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

print("Store values in all 3 objects")
print("-"*20)
# ----------------

Employee.company_name = "XYZ company"
# Internally, it will create new variable 'company_name' inside the 'Employee' object and store value
Employee.company_location = "XYZ location"
# Internally, it will create new variable 'company_location' inside the 'Employee' object and store value

# So, inside Employee object, we have 2 variables i.e, company_name and company_location


e1.name = "emp-1"
# Internally, it will create new variable 'name' inside the 'e1' object and store value
e1.email = "emp-1@someemail.com"
# Internally, it will create new variable 'email' inside the 'e1' object and store value

# So, inside e1 object, we have 2 variables i.e, name and email

e2.name = "emp-2"
# Internally, it will create new variable 'name' inside the 'e2' object and store value
e2.email = "emp-2@someemail.com"
# Internally, it will create new variable 'email' inside the 'e2' object and store value
e2.phone = 123456
# Internally, it will create new variable 'phone' inside the 'e2' object and store value

# So, inside e2 object, we have 3 variables i.e, name, email and phone

print("#"*40, end="\n\n")
#############################

print("Access data from each object")
print("-"*20)
# ----------------

print("Company Name:", Employee.company_name)
print("Company Location:", Employee.company_location, end="\n\n")

print("Employee 1 Name:", e1.name)
print("Employee 1 Email:", e1.email)

print("Employee 2 Name:", e2.name)
print("Employee 2 Email:", e2.email)
print("Employee 2 Phone:", e2.phone)

print("#"*40, end="\n\n")
#############################