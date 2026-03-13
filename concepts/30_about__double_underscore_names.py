"""
__ double underscore names:

- Inside class, we can see, some of the names are staring with __ (double underscore) and ending with
    __ (double underscore)

- These  __ (double underscore) are system defined or predefined names

- These __ (double underscore) are used in following cases

    1) -- used for methods present inside 'object' class
        example: __new__() -> CONSTRUCTOR
        __init__() -> INITIALIZER

    2) __ names are used to provide name to each and every operators like
        __add__ is for +, __sub__ is for -, __mul__ is for *

    3) __names are used for some functions like len()

- We are not calling these __ methods directly using their name,
    instead we are accessing these methods through some operator or through
    some functions.

- Complete list: https://docs.python.org/3/reference/datamodel.html#special-method-names
"""