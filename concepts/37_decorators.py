"""
Decorators: Decorator Design Pattern
https://en.wikipedia.org/wiki/Decorator_pattern
"""

print("WITHOUT using decorator")
print("-"*20)
# ----------------


def add(a,b):
    print("Result is:")
    print(a+b)
    print("End of the result", end="\n\n")

def sub(a,b):
    print("Result is:")
    print(a-b)
    print("End of the result", end="\n\n")


def mul(a,b):
    print("Result is:")
    print(a*b)
    print("End of the result", end="\n\n")

def div(a,b):
    print("Result is:")
    print(a/b)
    print("End of the result", end="\n\n")

add(10, 20)
sub(10,20)
mul(10,20)
div(10,20)

print("#"*40, end="\n\n")
#############################

print("USING decorator: PARTIAL IMPLEMENTATION")
print("-"*20)
# ----------------

def my_decorator(my_function): # my_function=mul
    # def wrapper(*args, **kwargs):
    def nested_function(x, y): # x=10, y=20
        print("Result is:")
        my_function(x, y) # mul(10,20)
        print("End of the result", end="\n\n")
    return nested_function


def add(a,b):
    print(a+b)

inner_function_reference = my_decorator(add)
# 'inner_function_reference' will be having reference to 'nested_function'
inner_function_reference(10,20)

def sub(a,b):
    print(a-b)

inner_function_reference = my_decorator(sub)
# 'inner_function_reference' will be having reference to 'nested_function'
inner_function_reference(10,20)


def mul(a,b):
    print(a*b)

inner_function_reference = my_decorator(mul)
# 'inner_function_reference' will be having reference to 'nested_function'
inner_function_reference(10,20)

def div(a,b):
    print(a/b)

inner_function_reference = my_decorator(div)
# 'inner_function_reference' will be having reference to 'nested_function'
inner_function_reference(10,20)

print("#"*40, end="\n\n")
#############################

print("USING decorator: FINAL IMPLEMENTATION")
print("-"*20)
# ----------------

def my_decorator(my_function): # my_function=mul
    # def wrapper(*args, **kwargs):
    def nested_function(x, y): # x=10, y=20
        print("Result is:")
        my_function(x, y) # mul(10,20)
        print("End of the result", end="\n\n")
    return nested_function


@my_decorator
def add(a,b):
    print(a+b)

add(10,20)

# @my_decorator will take care executing below 2 steps
# inner_function_reference = my_decorator(add)
# inner_function_reference(10,20)

@my_decorator
def sub(a,b):
    print(a-b)

sub(10,20)
# @my_decorator will take care executing below 2 steps
# inner_function_reference = my_decorator(sub)
# inner_function_reference(10,20)

@my_decorator
def mul(a,b):
    print(a*b)

mul(10,20)
# @my_decorator will take care executing below 2 steps
# inner_function_reference = my_decorator(mul)
# inner_function_reference(10,20)

@my_decorator
def div(a,b):
    print(a/b)

div(10,20)
# @my_decorator will take care executing below 2 steps
# inner_function_reference = my_decorator(div)
# inner_function_reference(10,20)

print("#"*40, end="\n\n")
#############################