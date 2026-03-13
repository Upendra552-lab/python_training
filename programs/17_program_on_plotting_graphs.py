"""
Libraries for plotting graphs

matplotlib:
    https://pypi.org/project/matplotlib/

seaborn:
    https://pypi.org/project/seaborn/
"""

print("Get data from myexpenses.xlsx")
print("-"*20)
# ----------------

import pandas as pd
my_expenses_df = pd.read_excel("myexpenses.xlsx")
print(my_expenses_df)

print("#"*40, end="\n\n")
#############################

print("Graph-1: Using Seaborn")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.lineplot(data=my_expenses_df, x="Month", y="Amount Spent")
plt.title("Graph-1: Monthly Expenses Using Seaborn ")
plt.show()

print("#"*40, end="\n\n")
#############################

print("Graph-2: Using Seaborn")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt

import seaborn as sns
sns.barplot(data=my_expenses_df, x="Month", y="Amount Spent")
plt.title("Graph-2: Monthly Expenses Using Seaborn ")
plt.show()

print("#"*40, end="\n\n")
#############################

print("Graph-3: Using matplotlib")
print("-"*20)
# ----------------

import matplotlib.pyplot as plt
plt.bar(my_expenses_df["Month"], my_expenses_df["Amount Spent"])
plt.title("Graph-3: Monthly Expenses Using Matplotlib ")
plt.show()

# import seaborn as sns
# sns.barplot(data=my_expenses_df, x="Month", y="Amount Spent")
# plt.show()

print("#"*40, end="\n\n")
#############################