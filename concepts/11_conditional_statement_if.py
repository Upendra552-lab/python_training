"""
Conditional statement 'if': We can execute block of code providing some condition
"""

print("Using only 'if-block'")
print("-"*20)
# ----------------

x = 10
if x == 10 and x < 100:
    print("X is equal to 10: Line-1")
    print("X is equal to 10: Line-2")
    print("X is equal to 10: Line-3")
    print("X is equal to 10: Line-4")
    print("X is equal to 10: Line-5")

if x > 10:
    print("X is greater to 10: Line-1")
    print("X is greater to 10: Line-2")
    print("X is greater to 10: Line-3")
    print("X is greater to 10: Line-4")
    print("X is greater to 10: Line-5")

if x < 10:
    print("X is less than 10: Line-1")
    print("X is less than 10: Line-2")
    print("X is less than 10: Line-3")
    print("X is less than 10: Line-4")
    print("X is less than 10: Line-5")

print("#"*40, end="\n\n")
#############################

print("Using only 'if-block and elif-block'")
print("-"*20)
# ----------------

x = 10
if x == 10 and x < 100:
    print("X is equal to 10: Line-1")
    print("X is equal to 10: Line-2")
    print("X is equal to 10: Line-3")
    print("X is equal to 10: Line-4")
    print("X is equal to 10: Line-5")

elif x > 10:
    print("X is greater to 10: Line-1")
    print("X is greater to 10: Line-2")
    print("X is greater to 10: Line-3")
    print("X is greater to 10: Line-4")
    print("X is greater to 10: Line-5")

elif x < 10:
    print("X is less than 10: Line-1")
    print("X is less than 10: Line-2")
    print("X is less than 10: Line-3")
    print("X is less than 10: Line-4")
    print("X is less than 10: Line-5")

print("#"*40, end="\n\n")
#############################


print("Using 'if-block and elif-block and else-block'")
print("-"*20)
# ----------------

x = 10
if x == 10 and x < 100:
    print("X is equal to 10: Line-1")
    print("X is equal to 10: Line-2")
    print("X is equal to 10: Line-3")
    print("X is equal to 10: Line-4")
    print("X is equal to 10: Line-5")

elif x > 10:
    print("X is greater to 10: Line-1")
    print("X is greater to 10: Line-2")
    print("X is greater to 10: Line-3")
    print("X is greater to 10: Line-4")
    print("X is greater to 10: Line-5")

else:
    print("X is less than 10: Line-1")
    print("X is less than 10: Line-2")
    print("X is less than 10: Line-3")
    print("X is less than 10: Line-4")
    print("X is less than 10: Line-5")

print("#"*40, end="\n\n")
#############################

print("if-block with str/list/tuple any other collection")
print("-"*20)
# ----------------

my_string = "Python"
print("my_string: ",  my_string, end="\n\n")

if "th" in my_string:
    print("substring 'th' found")

print("#"*40, end="\n\n")
#############################


print("if-block with str/list/tuple any other collection")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list: ", my_list, end="\n\n")

if "emp-1" in my_list:
    print("value 'emp-1' found")


print("#"*40, end="\n\n")
#############################