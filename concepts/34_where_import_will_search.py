"""
2 things here,
1. List of directories where import will search for the libraries
2. How to add new location to import search path
"""

print("1. List of directories where import will search for the libraries")
print("-"*20)
# ----------------

import sys
print(sys.path) # import will refer this list directories

print("#"*40, end="\n\n")
#############################

print("2. How to add new location to import search path")
print("-"*20)
# ----------------

import sys

new_location_1 = r"D:\mylib1"
sys.path.append(new_location_1)

new_location_2 = r"D:\mylib2"
sys.path.append(new_location_2)

print(sys.path)

# NOTE: 1st we need to add new location to sys.path, then write import statement
# so that import will look in new locations as well

print("#"*40, end="\n\n")
#############################