"""
In this program, we are providing implementation for below 2 methods

7. Write method to get company name and company location which is present inside CLASS-OBJECT
    and get employee name, email and phone which is present inside 'INSTANCE-OBJECT' then
    write both company and employee details to json file

8. Write method to get company and employee details from json file

"""

"""
We will decide, which object access we need inside each method

7. Write method to get company name and company location which is present inside CLASS-OBJECT
    and get employee name, email and phone which is present inside 'INSTANCE-OBJECT' then
    write both company and employee details to json file
    - Inside this method, we need access to both CLASS-OBJECT and INSTANCE-OBJECT

8. Write method to get company and employee details from json file
    - inside this method, we DON'T need access to both CLASS-OBJECT and INSTANCE-OBJECT
"""

"""
In this program, we are not adding these 2 methods to existing class,
instead using INHERITANCE, we are extending existing class and creating new class.
In new class, automatically, existing class methods will come and we will write
above 2 methods.
"""

print("Existing Class: EmployeeClassVersion1")
print("-"*20)
# ----------------

class EmployeeClassVersion1:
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

print("Existing Class: EmployeeClassVersion2 which is subclass of EmployeeClassVersion1")
print("-"*20)
# ----------------

# EmployeeClassVersion2 inherited from EmployeeClassVersion1
# EmployeeClassVersion2 is called subclass and EmployeeClassVersion2 is called super class
class EmployeeClassVersion2(EmployeeClassVersion1):
    # 3. Write method to store employee name, email and phone inside 'INSTANCE-OBJECT'
    #       - Inside this method, we need access to 'INSTANCE-OBJECT'
    def store_employee_details(self, name, email, phone=None):
        self.employee_name = name
        self.employee_email = email
        self.employee_phone = phone

    # 4. Write method to get employee name, email and phone which is present inside 'INSTANCE-OBJECT'
    #       - Inside this method, we need access to 'INSTANCE-OBJECT'
    def get_employee_details(self):
        employee_details = {"employee_name": self.employee_name, "employee_email": self.employee_email, "employee_phone": self.employee_phone}
        return employee_details

print("#"*40, end="\n\n")
#############################

print("Existing Class: EmployeeClassVersion3 which is subclass of EmployeeClassVersion2")
print("-"*20)
# ----------------

class EmployeeClassVersion3(EmployeeClassVersion2):
    # 5. Write method to get company name and company location which is present inside CLASS-OBJECT
    #     and write company details to json file
    #     - Inside this method, we need access to CLASS-OBJECT
    @classmethod
    def write_company_details_to_json(cls, output_json_file_path):
        # 1-way
        company_details = cls.get_company_details()
        # OR
        # 2-way
        company_details = {"company_name": cls.company_name, "company_location": cls.company_location}

        my_json_file_handle = open(file=output_json_file_path, mode="w")
        import json
        json.dump(company_details, my_json_file_handle)
        my_json_file_handle.close()

    # 6. Write method to get company details from json file
    #     - Inside this method, we DON'T need access to both CLASS-OBJECT and INSTANCE-OBJECT
    @staticmethod # This decorator will take care of NOT passing any object to below method
    def get_company_details_from_json(out_json_file_path):
        my_json_file_handle = open(file=out_json_file_path, mode="r")
        import json
        company_details = json.load(my_json_file_handle)
        my_json_file_handle.close()
        return company_details

print("#"*40, end="\n\n")
#############################

print("New Class: EmployeeClassVersion4 which is subclass of EmployeeClassVersion3")
print("-"*20)
# ----------------

class EmployeeClassVersion4(EmployeeClassVersion3):
    # 7. Write method to get company name and company location which is present inside CLASS-OBJECT
    #     and get employee name, email and phone which is present inside 'INSTANCE-OBJECT' then
    #     write both company and employee details to json file
    #     - Inside this method, we need access to both CLASS-OBJECT and INSTANCE-OBJECT
    def write_both_employee_company_details_to_json(self, class_object, output_json_file_path):
        company_details = class_object.get_company_details()
        employee_details = self.get_employee_details()
        master_dictionary = {"employee_details": employee_details, "company_details": company_details}
        my_json_file_handle = open(file=output_json_file_path, mode="w")
        import json
        json.dump(master_dictionary, my_json_file_handle)
        my_json_file_handle.close()

    #
    # 8. Write method to get company and employee details from json file
    #     - inside this method, we DON'T need access to both CLASS-OBJECT and INSTANCE-OBJECT
    @staticmethod
    def get_both_employee_company_details_from_json(output_json_file_path):
        my_json_file_handle = open(file=output_json_file_path, mode="r")
        import json
        both_details = json.load(my_json_file_handle)
        my_json_file_handle.close()
        return both_details

print("#"*40, end="\n\n")
#############################

# ----------------
# How to pass both CLASS-OBJECT and INSTANCE-OBJECT to method
# ----------------
# We have 3 options to pass both CLASS-OBJECT and INSTANCE-OBJECT to method
#
# OPTION-1: write INSTANCE-METHOD
#       - Here, automatically INSTANCE object will be passed in 1st argument
#       - in 2nd argument, MANUALLY pass CLASS-object
#
# OPTION-2: write CLASS-METHOD
#       - Here, automatically CLASS object will be passed in 1st argument
#       - in 2nd argument, MANUALLY pass INSTANCE-object
#
# OPTION-3: write STATIC-METHOD
#       - Here, NO object will be passed in 1st argument
#           So, MANUALLY pass both INSTANCE-object and CLASS-OBJECT
#
#
# any OPTION  is fine, BUT we selected OPTION-1 where
#   - instance object will be automatically passed to 1st argument
#   - No need to specify something like @classmethod
#############################


print("Testing Existing Features of EmployeeClassVersion4: PART-1")
print("-"*20)
# ----------------

# Store company details
EmployeeClassVersion4.store_company_details("XYZ Company", "XYZ Location")

# create objects
e1 = EmployeeClassVersion4()
e2 = EmployeeClassVersion4()

# Store both employee details
e1.store_employee_details("emp-1", "emp-1@someemail.com")
e2.store_employee_details("emp-2", "emp-2@someemail.com", 123456)

# print all information
print("Company Details: ", EmployeeClassVersion4.get_company_details())
print("Employee 1 Details: ", e1.get_employee_details())
print("Employee 2 Details: ", e2.get_employee_details())

print("#"*40, end="\n\n")
#############################


print("Testing Existing Features of EmployeeClassVersion4 : PART-2")
print("-"*20)
# ----------------

EmployeeClassVersion4.write_company_details_to_json("company_details.json")
print("Created 'company_details.json' file, Please check")

company_details = EmployeeClassVersion4.get_company_details_from_json("company_details.json")
print(company_details)

print("#"*40, end="\n\n")
#############################

print("Testing NEW Features of EmployeeClassVersion4 ")
print("-"*20)
# ----------------

# 1st argument: e1 : which is automatically passed to 'cls'
# 2nd argument: class object
# 3rd argument: json file pth
e1.write_both_employee_company_details_to_json(EmployeeClassVersion4, "both_details.json")

both_details = e1.get_both_employee_company_details_from_json("both_details.json")
print(both_details)

print("#"*40, end="\n\n")
#############################