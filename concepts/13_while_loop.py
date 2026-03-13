"""
while-loop: We can provide the condition, then till that condition is true, we can run the loop
"""
print("While-loop example")
print("-"*20)
# ----------------

x = 0
while x < 5:
    print("line-1: value of x is:", x)
    print("line-2: value of x is:", x)
    print("line-3: value of x is:", x, end="\n\n")
    x = x + 1

print("#"*40, end="\n\n")
#############################

print("'break-statement:' use break statement to end while-loop in between")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-2", "emp-3", "emp-4", "emp-5"]
print("my_list", my_list, end="\n\n")

# End for loop once we reach emp-3.

index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1
    print("Value of j is:", j)
    if j == "emp-3":
        print("\nGot value 'emp-3'")
        print("MANUALLY ending for-loop using 'break-statement:'\n")
        break

# USing for-loop
#
# for j in my_list:
#     print("Value of j is:", j)
#     if j == "emp-3":
#         print("\nGot value 'emp-3'")
#         print("MANUALLY ending for-loop using 'break-statement:'\n")
#         break

print("#"*40, end="\n\n")
#############################

print("'continue-statement:' use continue statement to skip iteration")
print("-"*20)
# ----------------

my_list = ["emp-1", "emp-3", "emp-2", "emp-3", "emp-4",  "emp-3", "emp-5"]
print("my_list", my_list, end="\n\n")


index_no = 0
while index_no < len(my_list):
    j = my_list[index_no]
    index_no = index_no + 1

    # We don't want to execute below code for 'emp-3'.
    # So, value 'emp-3' is not required
    if j == "emp-3":
        print("\nGot value 'emp-3'")
        print("MANUALLY sending to next iteration using 'continue-statement:'\n")
        continue
    print("Line-1: Value of j is:", j)
    print("Line-2: Value of j is:", j)
    print("Line-3: Value of j is:", j, end="\n\n")


# Skip if value is 'emp-3'
# for j in my_list:
#     # We don't want to execute below code for 'emp-3'.
#     # So, value 'emp-3' is not required
#     if j == "emp-3":
#         print("\nGot value 'emp-3'")
#         print("MANUALLY sending to next iteration using 'continue-statement:'\n")
#         continue
#     print("Line-1: Value of j is:", j)
#     print("Line-2: Value of j is:", j)
#     print("Line-3: Value of j is:", j, end="\n\n")

print("#"*40, end="\n\n")
#############################