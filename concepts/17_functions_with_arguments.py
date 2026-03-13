"""
In this program, we are discussing case-2, which is
case-2: How to pass values to variables present inside the function
"""
"""
Total we have 4 types of arguments
1. positional arguments
2. keyword arguments
3. variable positional arguments
4. variable keyword arguments
"""

"""
In this program, we will discuss, 
1. positional arguments
2. keyword arguments 
"""

"""
Using below 2 types of arguments,
1. positional arguments
2. keyword arguments 

we can write functions in 3 ways,

1-way: we can write function which can take both positional and keyword arguments
    - For this function, we can pass only values OR we can also specify both argument-name and value
2-way: we can write function which can take ONLY positional arguments
    - For this function, we can pass only values 
3-way: we can write function which can take ONLY keyword arguments
    - For this function, we can pass only argument-name and value format. 
        passing only values will not be allowed here
"""
print("""1-way: we can write function which can take both positional and keyword arguments
    - For this function, we can pass only values OR we can also specify both argument-name and value""")
print("-"*20)
# ----------------

def employee(name, company):
    return {"name": name, "company": company}

# OPTION-1: We can pass only values
received_value = employee("emp-1", "company-1")
print("received_value is:", received_value)

# OPTION-2: We can specify both argument-name and value
received_value = employee(name="emp-1", company="company-1")
print("received_value is:", received_value)

print("#"*40, end="\n\n")
#############################

print("""2-way: we can write function which can take ONLY positional arguments
    - For this function, we can pass only values """)
print("-"*20)
# ----------------

# / -> is just syntax to tell it positional arguments where we can pass only values
# / -> is not counted as an argument,
#       so, below function is having only 2 arguments i.e, name and company
# / -> We are not passing any values to /

def employee(name, company, /):
    return {"name": name, "company": company}

# OPTION-1: We can pass only values
received_value = employee("emp-1", "company-1")
print("received_value is:", received_value)

# OPTION-2 will not work here

# OPTION-2: We can specify both argument-name and value
# received_value = employee(name="emp-1", company="company-1")
# print("received_value is:", received_value)

print("#"*40, end="\n\n")
#############################

print("""3-way: we can write function which can take ONLY keyword arguments
    - For this function, we can pass only argument-name and value format. 
        passing only values will not be allowed here""")
print("-"*20)
# ----------------

# * -> is just syntax to tell it is keyword arguments where we can pass only specifying both argument-name and value
# * -> is not counted as an argument,
#       so, below function is having only 2 arguments i.e, name and company
# * -> We are not passing any values to *

def employee(*, name, company):
    return {"name": name, "company": company}

# OPTION-1 will not work here

# OPTION-1: We can pass only values
# received_value = employee("emp-1", "company-1")
# print("received_value is:", received_value)

# OPTION-2: We can specify both argument-name and value
received_value = employee(name="emp-1", company="company-1")
print("received_value is:", received_value)

print("#"*40, end="\n\n")
#############################