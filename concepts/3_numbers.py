"""
Numbers:
        - We have option to store numbers like 10, 12.5 etc
"""

print("How to store numbers like 10, 12.5 etc?")
# print("------------")
print("-"*20) # repeat string "-" 20 times
# ----------------

a = 10
# Internally, it will create object of builtin class 'int' in memory location and store value inside that object
b = 12.5
# Internally, it will create object of builtin class 'float' in memory location and store value inside that object
c = a + b
# Internally, it will create object of builtin class 'float' in memory location and store value inside that object
print("Value of a:", a)
print("Value of b:", b)
print("Value of c:", c)

print("#"*40, end="\n\n") # put 2 newline at the end of print
# for print() function, we can pass 'end' parameter
# default value of end="\n", which means, after printing all the values, at the end put \n i.e, one newline character
#############################

# ----------------
# Documentation
# ----------------
# https://docs.python.org/3/
# https://docs.python.org/3/reference/index.html
# https://docs.python.org/3/library/index.html
#############################

print("Shortcut to know all builtins")
print("-"*20)
# ----------------

print(dir(__builtins__))

print("#"*40, end="\n\n")
#############################