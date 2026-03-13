"""
Pandas Library:
https://pypi.org/project/pandas/
"""

"""
About Pandas Library:
- Pandas Library is for processing tabular data like csv, xlsx etc
- Pandas Library will be having many functions and classes
- Few function names are: read_csv, read_excel etc
- Few class names are: DataFrame, Series etc
"""

"""
About DataFrame class:
- DataFrame class is main class
- DataFrame class is having methods related to tabular data processing
"""
print("Inside pandas library")
print("-"*20)
# ----------------

import pandas as pd
print(dir(pd))

print("#"*40, end="\n\n")
#############################

print("Inside DataFrame class")
print("-"*20)
# ----------------

import pandas as pd
print(dir(pd.DataFrame))

print("#"*40, end="\n\n")
#############################

print('DataFrame class example-1')
print("Store data")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([ [10, 20, 30, 40, 50], [60, 70, 80, 90, 100], [110, 120, 130, 140, 150], [160, 170, 180, 190, 200], [210, 220, 230, 240, 250] ])
print(my_df)

print("#"*40, end="\n\n")
#############################

print('DataFrame class example-2')
print("Store data")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
                       [10, 20, 30, 40, 50],
                       [60, 70, 80, 90, 100],
                       [110, 120, 130, 140, 150],
                       [160, 170, 180, 190, 200],
                       [210, 220, 230, 240, 250] ], index=["r1", "r2", "r3", "r4", "r5"], columns=["c1", "c2", "c3", "c4", "c5"])
print(my_df)

print("#"*40, end="\n\n")
#############################

print("Slicing Example")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[  row index , column index ]
print("One Cell:", my_df.iloc[2 , 2], end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################

print("Slicing Example")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[  row index , column index ]
print("Third row:", my_df.iloc[2], end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################

print("Slicing Example")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[  row index , column index ]
print("Third Column:", my_df.iloc[ : , 2], end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################

print("Slicing Example")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[  row index , column index ]
print("Few Rows (2, 3, 4):", my_df.iloc[1:4], end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################


print("Slicing Example")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[  row index , column index ]
print("Few Columns (2, 3, 4):", my_df.iloc[ : , 1:4], end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################


print("Slicing Example")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

# iloc[  row index , column index ]
print("Few Rows (2, 3, 4) and Few Columns (2, 3, 4):", my_df.iloc[ 1:4 , 1:4], end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################

print("sum() method example-1")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")


print("columnwise sum():", my_df.sum(), end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################

print("sum() method example-2")
print("-"*20)
# ----------------

import pandas as pd
my_df = pd.DataFrame([
    [10, 20, 30, 40, 50],
    [60, 70, 80, 90, 100],
    [110, 120, 130, 140, 150],
    [160, 170, 180, 190, 200],
    [210, 220, 230, 240, 250] ])
print("my_df:", my_df, sep="\n", end="\n\n")

print("Total sum():", my_df.sum().sum(), end="\n", sep="\n")

print("#"*40, end="\n\n")
#############################