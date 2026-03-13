"""
How to add methods?
"""

"""
Requirement:
1. Write method to store company name and company location inside CLASS-OBJECT
2. Write method to get company name and company location which is present inside CLASS-OBJECT
3. Write method to store employee name, email and phone inside 'INSTANCE-OBJECT'
4. Write method to get employee name, email and phone which is present inside 'INSTANCE-OBJECT'
5. Write method to get company name and company location which is present inside CLASS-OBJECT
    and write company details to json file
6. Write method to get company details from json file
7. Write method to get company name and company location which is present inside CLASS-OBJECT
    and get employee name, email and phone which is present inside 'INSTANCE-OBJECT' then
    write both company and employee details to json file
8. Write method to get company and employee details from json file
"""

"""
How to add methods?
"""

"""
Requirement:
1. Write method to store company name and company location inside CLASS-OBJECT
2. Write method to get company name and company location which is present inside CLASS-OBJECT
3. Write method to store employee name, email and phone inside 'INSTANCE-OBJECT'
4. Write method to get employee name, email and phone which is present inside 'INSTANCE-OBJECT'
5. Write method to get company name and company location which is present inside CLASS-OBJECT
    and write company details to json file
6. Write method to get company details from json file
7. Write method to get company name and company location which is present inside CLASS-OBJECT
    and get employee name, email and phone which is present inside 'INSTANCE-OBJECT' then
    write both company and employee details to json file
8. Write method to get company and employee details from json file
"""

"""
In this program, we are implementing below 2 methods

1. Write method to store company name and company location inside CLASS-OBJECT
2. Write method to get company name and company location which is present inside CLASS-OBJECT
"""

"""
Inside each method, Decide which object access required?

1. Write method to store company name and company location inside CLASS-OBJECT
    - Here, inside this method, we need a access to CLASS-OBJECT

2. Write method to get company name and company location which is present inside CLASS-OBJECT
    - Here, inside this method, we need a access to CLASS-OBJECT
"""

print("Writing Employee Class")
print("-"*20)
# ----------------

class Employee:
    # 1. Write method to store company name and company location inside CLASS-OBJECT
    # - Here, inside this method, we need access to CLASS-OBJECT
    @classmethod
    def store_company_details(cls, company_name, company_location):
        cls.company_name = company_name
        cls.company_location = company_location

    # 2. Write method to get company name and company location which is present inside CLASS-OBJECT
    # - Here, inside this method, we need  access to CLASS-OBJECT
    @classmethod
    def get_company_details(cls):
        company_details = {"company_name": cls.company_name, "company_location": cls.company_location}
        return company_details

print("#"*40, end="\n\n")
#############################

# ----------------
# Not required to create Instance object
# ----------------
# - Since both the methods need only class-object access,
#   so, no need of creating any instance objects
#############################

print("Store and get company details from CLASS-OBJECT")
print("-"*20)
# ----------------

Employee.store_company_details("XYZ Company", "XYZ Location")
# Internally, it will pass object 'Employee' to 'cls',
company_details = Employee.get_company_details()
# Internally, it will pass object 'Employee' to 'cls',
print("Company details from CLASS-OBJECT:", company_details)

print("#"*40, end="\n\n")
#############################

# ----------------
# About @classmethod
# ----------------
# - @classmethod is called decorator
# - @classmethod is just another function
# - @classmethod will take care of passing class object 'Employee'
#   to 'cls' even though if we call that method using instance objects like e1 & e2
#   example:
#   e1.get_company_details()
#   Internally, @classmethod decorator
#   will not pass 'e1' to 'cls' instead it will pass class object 'Employee' to /cls'
#############################