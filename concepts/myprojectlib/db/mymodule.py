"""
In this file, we are keeping
- all variables
- all functions
- all classes
which we are planning to use it in other programs

This file is also called as PYTHON-MODULE or PYTHON-LIBRARY
"""

course = "Python"

def my_add_function(a, b):
    return a + b

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    def get_details(self):
        return {"name": self.name, "salary": self.salary}