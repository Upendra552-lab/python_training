"""
In this program, we will discuss

3. variable positional arguments
4. variable keyword arguments
"""

print("Function with variable positional arguments")
print("-"*20)
# ----------------

# *a -> variable positional argument
# *a -> can accept 0 or more values
# *a -> will keep all values in TUPLE
#
def my_add_function(*a):
    print("Received all values and keeping all values in tuple: ", a)

my_add_function()
my_add_function(10)
my_add_function(10, 20, 30, 40, 50, 60)

print("#"*40, end="\n\n")
#############################

print("Functions with variable keyword arguments")
print("-"*20)
# ----------------

# **a -> variable keyword argument
# **a -> can accept 0 or more values
# **a -> will keep all values in DICTIONARY
#
def employee_profile(**a):
    print("Received all values and keeping all values in dictionary: ", a)

employee_profile()
employee_profile(name="emp-1")
employee_profile(name="emp-2", company="Company-2", email="emp-2@someemail.com")

print("#"*40, end="\n\n")
#############################