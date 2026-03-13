"""
for-loop: Iterate any collection like str, list, tuple etc
"""

print("Iterate strings")
print("-"*20)
# ----------------

my_string = "Python"
print("my_string", my_string, end="\n\n")

for i in my_string:
    print("Value of i is:", i)

print("#"*40, end="\n\n")
#############################

print("Iterate list")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4"]
print("my_list", my_list, end="\n\n")

for j in my_list:
    print("Value of j is:", j)

print("#"*40, end="\n\n")
#############################


print("Iterate Dictionary")
print("-"*20)
# ----------------

my_dictionary = {"course": "python", "location": "India", "mode": "online"}
print("my_dictionary", my_dictionary, end="\n\n")

for k in my_dictionary: # by default, it will iterate key
    print("KEY:", k)
    print("VALUE:", my_dictionary[k], end="\n\n")


print("#"*40, end="\n\n")
#############################


print("'break-statement:' use break statement to end for-loop in between")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list", my_list, end="\n\n")

# End for loop once we reach emp-3.

for j in my_list:
    print("Value of j is:", j)
    if j == "emp-3":
        print("\nGot value 'emp-3'")
        print("MANUALLY ending for-loop using 'break-statement:'\n")
        break

print("#"*40, end="\n\n")
#############################

print("'continue-statement:' use continue statement to skip iteration")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-3", "emp-2", "emp-3", "emp-4",  "emp-3", "emp-5"]
print("my_list", my_list, end="\n\n")

# Skip if value is 'emp-3'
for j in my_list:
    # We don't want to execute below code for 'emp-3'.
    # So, value 'emp-3' is not required
    if j == "emp-3":
        print("\nGot value 'emp-3'")
        print("MANUALLY sending to next iteration using 'continue-statement:'\n")
        continue
    print("Line-1: Value of j is:", j)
    print("Line-2: Value of j is:", j)
    print("Line-3: Value of j is:", j, end="\n\n")

print("#"*40, end="\n\n")
#############################

