"""
Generators: We can create object/value whenever we required (on-the-fly we can create value/object)
"""

print("WITHOUT using generators")
print("-"*20)
# ----------------

def my_square_function(my_list):
    squared_list = []
    for item in my_list:
        squared_list.append(item * item)
    return squared_list

L = [10, 20, 30, 40, 50]
received_squared_list = my_square_function(L)
print("received_squared_list:", received_squared_list, end="\n\n")

# Assume, our requirement is to print each squared value using for-loop.
# No need to square all values first then using one by one. If we can square the
#   value on the fly also fine

for i in received_squared_list:
    print("Squared Value:", i)

print("#"*40, end="\n\n")
#############################

print("USING generators")
print("-"*20)
# ----------------

def generator_my_square_function(my_list):
    for item in my_list:
        yield item * item

L = [10, 20, 30, 40, 50]
generator_object = generator_my_square_function(L)
print("generator_object:", generator_object, end="\n\n")

# Assume, our requirement is to print each squared value using for-loop.
# No need to square all values first then using one by one. If we can square the
#   value on the fly also fine

for i in generator_object:
    print("Squared Value:", i)

print("#"*40, end="\n\n")
#############################