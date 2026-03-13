"""
2 cases we are planning discuss,
case-1: How to access values outside the function
case-2: How to pass values to variables present inside the function

In this program, we will discuss case-1
"""
# ----------------
# To access values outside the function, we need to follow below 2 steps
# ----------------
# Step-1: inside function, use 'return-statement' to specify which value to send
# Step-2: while calling the function, assign function call to some variable,
#   so that return value from the function will be stored on that variable
#############################

print("Function with SINGLE return value")
print("-"*20)
# ----------------

def employee():
    name = "emp-1"
    company = "company-1"
    print("Inside function, Name is:", name)
    print("Inside function, Company is:", company, end="\n\n")
    # Step-1: inside function, use 'return-statement' to specify which value to send
    return name

# Step-2: while calling the function, assign function call to some variable,
#   so that return value from the function will be stored on that variable
received_value = employee()
print("outside the function, received_value is:", received_value)

print("#"*40, end="\n\n")
#############################


# print("Testing input() function")
# print("-" * 20)
# # ----------------
#
# name = input("Enter your name: ")
# age = input("Enter your age: ")
# print("Received name from input() function: ", name)
# print("Received age from input() function: ", age)
#
# print("#" * 40, end="\n\n")
# #############################

print("Function with returning MULTIPLE values: TUPLE")
print("-"*20)
# ----------------

def employee():
    name = "emp-1"
    company = "company-1"
    print("Inside function, Name is:", name)
    print("Inside function, Company is:", company, end="\n\n")
    # Step-1: inside function, use 'return-statement' to specify which value to send
    return (name, company)

# Step-2: while calling the function, assign function call to some variable,
#   so that return value from the function will be stored on that variable
received_value = employee()
print("outside the function, received_value is:", received_value)

print("#"*40, end="\n\n")
#############################

print("Function with returning MULTIPLE values: LIST")
print("-"*20)
# ----------------

def employee():
    name = "emp-1"
    company = "company-1"
    print("Inside function, Name is:", name)
    print("Inside function, Company is:", company, end="\n\n")
    # Step-1: inside function, use 'return-statement' to specify which value to send
    return [name, company]

# Step-2: while calling the function, assign function call to some variable,
#   so that return value from the function will be stored on that variable
received_value = employee()
print("outside the function, received_value is:", received_value)

print("#"*40, end="\n\n")
#############################

print("Function with returning MULTIPLE values: DICTIONARY")
print("-"*20)
# ----------------

def employee():
    name = "emp-1"
    company = "company-1"
    print("Inside function, Name is:", name)
    print("Inside function, Company is:", company, end="\n\n")
    # Step-1: inside function, use 'return-statement' to specify which value to send
    return {"name": name, "company": company}

# Step-2: while calling the function, assign function call to some variable,
#   so that return value from the function will be stored on that variable
received_value = employee()
print("outside the function, received_value is:", received_value)

print("#"*40, end="\n\n")
#############################