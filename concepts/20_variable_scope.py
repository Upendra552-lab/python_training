"""
Scope:
1. Local Scope
2. Enclosed Scope
3. Global Scope
4. Builtin Scope: if variable name which we are accessing in the program is not
present in local/enclosed/global then it will check in builtin. If not found in
builtin also then it will throw error 'NameError'
"""
print("1. Local Scope")
print("-"*20)
# ----------------

def my_function():
    x = 10 # local scope
    print("Value of LOCAL SCOPE x is:", x)

my_function()

print("#"*40, end="\n\n")
#############################

print("2. Enclosed Scope")
print("-"*20)
# ----------------

def my_function_1():
    x = 10 # Enclosed scope: current function and nested function can access
    def my_function_2():
        nonlocal x # It refers, outer function variable x
        print("Accessing enclosed variable x:", x)
    my_function_2()

my_function_1()

print("#"*40, end="\n\n")
#############################

print("3. Global Scope")
print("-"*20)
# ----------------

z = 1000

def my_function():
    global z
    print("Accessing Global variable z:", z)

my_function()

print("#"*40, end="\n\n")
#############################