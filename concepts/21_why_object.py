"""
Why object?
- why object-oriented programming?

In this section,

Encapsulation:
    Idea of object is to keep DATA and METHODS together.
    keeping DATA and METHODS together, also called as ENCAPSULATION

Abstraction:
    We are writing methods inside each class, so that end user
    need to know how to use methods and no need to know how to implement
    each method. other way to say, to provide abstraction, we are writing methods
"""

print("METHODS present inside 'str' class")
print("-"*20)
# ----------------

print(dir(str))

print("#"*40, end="\n\n")
#############################

print("Creating object_1")
print("-"*20)
# ----------------

object_1 = "Hi"

print("#"*40, end="\n\n")
#############################

print("DATA present inside object_1")
print("-"*20)
# ----------------

print(object_1)

print("#"*40, end="\n\n")
#############################

print("METHODS present inside object_1")
print("-"*20)
# ----------------

print(dir(object_1))

print("#"*40, end="\n\n")
#############################

print("Creating object_2")
print("-"*20)
# ----------------

object_2 = "Hello"

print("#"*40, end="\n\n")
#############################

print("DATA present inside object_2")
print("-"*20)
# ----------------

print(object_2)

print("#"*40, end="\n\n")
#############################

print("METHODS present inside object_2")
print("-"*20)
# ----------------

print(dir(object_2))

print("#"*40, end="\n\n")
#############################