"""
Strings:
        - We have option to store text data like name, email-id, address, word, sentence, paragraphs etc
        - Automatically, index number will be assigned to each character
"""
print("Strings PART-1:")
print("How to store text data like name, email-id, address, word, sentence, paragraphs etc")
print("-"*20)
# ----------------

a = 'PERSON'
# Internally, it will create object of builtin class 'str' in the memory location then it will store values inside that object
print("Value of a:", a)

print("#"*40, end="\n\n")
#############################

print("Strings PART-2:")
print("How to store text data like name, email-id, address, word, sentence, paragraphs etc")
print("-"*20)
# ----------------

a = 'PERSON'
b = "PERSON'S"
c = """PERSON'S Height is xyz" (" represent inch)"""
d = '''PERSON'S Height is xyz" (" represent inch)'''
e = 'PERSON\'S' # \ -> escape character

print(a, b, c, d, e, end="\n\n") # default sep="ONE-SPACE", which means, put one space between each value
print(a, b, c, d, e, sep="\n", end="\n\n") # sep="\n", which means, put one \n between each value

print("#"*40, end="\n\n")
#############################


print("Strings PART-3:")
print("NON-raw format")
print("-"*20)
# ----------------

my_file_path_1 = "C:\newfolder\test.py"
# Inside text data, some characters with \ is having special meaning
# like for example, \n will automatically getting replace with newline
# \t  will automatically getting replace with tab-space
print(my_file_path_1)

print("#"*40, end="\n\n")
#############################

print("Strings PART-4:")
print("Raw format")
print("-"*20)
# ----------------

my_file_path_1 = r"C:\newfolder\test.py"
# r -> raw format, where characters with \ will not be having any special meaning
print(my_file_path_1)

print("#"*40, end="\n\n")
#############################

print("Strings PART-5:")
print("Convert non-raw format into Raw format")
print("-"*20)
# ----------------

my_file_path_1 = "C:\newfolder\test.py"

my_file_path_2 = repr(my_file_path_1)
print(my_file_path_2)

print("#"*40, end="\n\n")
#############################

print("Strings PART-6:")
print("Using variables inside text data")
print("-"*20)
# ----------------

x = 10
y = 20
z = f"Value of x is {x} and value of y is {y}"
# f -> format
# f -> replaces all {variable names} with value
print("Value of x:", x)
print("Value of y:", y)
print("Value of z:", z)

print("#"*40, end="\n\n")
#############################

print("Strings PART-7:")
print("Indexes: Each and every character will be having index number")
print("Using index number, we can do 4 things")
print("1st thing we can do using index number is: We can access individual character")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-1 in 5_strings.xlsx
print("Access 0th character using positive index number:",my_string[0])
print("Access 0th character using negative index number:",my_string[-8])

print("#"*40, end="\n\n")
#############################

print("Strings PART-8:")
print("Indexes: Each and every character will be having index number")
print("Using index number, we can do 4 things")
print("2nd thing we can do using index number is: We can get substring")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-2 in 5_strings.xlsx
print("substring from index-1 to 6 using positive index number:", my_string[1 : 6])
print("substring from index-1 to 6 using negative index number:", my_string[-7 : -2], end="\n\n")
# Here,
# - character at start index i.e, 1 will be included in the substring
# - character at end index i.e, 6 will be excluded in the substring

print("substring from index-1 to END using positive index number:", my_string[1 : ])
print("substring from index-1 to END using negative index number:", my_string[-7 : ], end="\n\n")

print("substring from BEGINNING to 6 using positive index number:", my_string[ : 6])
print("substring from BEGINNING to 6 using negative index number:", my_string[ : -2], end="\n\n")


print("#"*40, end="\n\n")
#############################

print("Strings PART-9:")
print("Indexes: Each and every character will be having index number")
print("Using index number, we can do 4 things")
print("3rd thing we can do using index number is: We can skip characters while getting substring")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-3 in 5_strings.xlsx

print("substring from index-1 to 6 using positive index number with default step value=1:", my_string[1 : 6])
print("substring from index-1 to 6 using negative index number with default step value=1:", my_string[-7 : -2], end="\n\n")
# default step value=1, which means,
# from index-1 to 6 give me every character where
# - character at start index i.e, 1 will be included in the substring
# - character at end index i.e, 6 will be excluded in the substring

print("substring from index-1 to 6 using positive index number with step value=1:", my_string[1 : 6 : 1])
print("substring from index-1 to 6 using negative index number with step value=1:", my_string[-7 : -2 : 1], end="\n\n")
# step value=1, which means,
# from index-1 to 6 give me every character where
# - character at start index i.e, 1 will be included in the substring
# - character at end index i.e, 6 will be excluded in the substring


print("substring from index-1 to 6 using positive index number with step value=2:", my_string[1 : 6 : 2])
print("substring from index-1 to 6 using negative index number with step value=2:", my_string[-7 : -2 : 2], end="\n\n")
# step value=2, which means,
# from index-1 to 6 give me every 2nd character where
# - character at start index i.e, 1 will be included in the substring
# - character at end index i.e, 6 will be excluded in the substring

print("substring from index-1 to 6 using positive index number with step value=3:", my_string[1 : 6 : 3])
print("substring from index-1 to 6 using negative index number with step value=3:", my_string[-7 : -2 : 3], end="\n\n")
# step value=3, which means,
# from index-1 to 6 give me every 3rd character where
# - character at start index i.e, 1 will be included in the substring
# - character at end index i.e, 6 will be excluded in the substring

print("#"*40, end="\n\n")
#############################

print("Strings PART-10:")
print("Indexes: Each and every character will be having index number")
print("Using index number, we can do 4 things")
print("4th thing we can do using index number is: We can get characters in reverse order")
print("-"*20)
# ----------------

my_string = "WEL COME"
print("my_string:", my_string, end="\n\n")

# Refer example-4 in 5_strings.xlsx

# Example to understand, reverse order
#
# Example:
# get substring from index-6 to index-1
#  then we must follow below steps
# step-1: start index should be 6
# step-2: end index should be 1
# step-3: step value should be negative. i.e, -1 here
# IMPORTANT: If we miss any step then we will get EMPTY string


print("substring from index-6 to 1 using positive index number with step value=-1:", my_string[6 : 1 : -1])
print("substring from index-6 to 1 using negative index number with step value=-1:", my_string[-2 : -7 : -1], end="\n\n")
# step value=-1, which means,
# from index-6 to 1 give me every character in reverse direction where
# - character at start index i.e, 6 will be included in the substring
# - character at end index i.e, 1 will be excluded in the substring

print("substring from index-6 to 1 using positive index number with step value=-2:", my_string[6 : 1 : -2])
print("substring from index-6 to 1 using negative index number with step value=-2:", my_string[-2 : -7 : -2], end="\n\n")
# step value=-2, which means,
# from index-6 to 1 give me every 2nd character in reverse direction where
# - character at start index i.e, 6 will be included in the substring
# - character at end index i.e, 1 will be excluded in the substring

print("substring from index-6 to 1 using positive index number with step value=-3:", my_string[6 : 1 : -3])
print("substring from index-6 to 1 using negative index number with step value=-3:", my_string[-2 : -7 : -3], end="\n\n")
# step value=-3, which means,
# from index-6 to 1 give me every 3rd character in reverse direction where
# - character at start index i.e, 6 will be included in the substring
# - character at end index i.e, 1 will be excluded in the substring

print("#"*40, end="\n\n")
#############################

print("Strings PART-12:")
print("Creating object_1")
print("-"*20)
# ----------------

object_1 = "Hi"

print("#"*40, end="\n\n")
#############################


print("Strings PART-13:")
print("DATA present inside object_1")
print("-"*20)
# ----------------

print(object_1)

print("#"*40, end="\n\n")
#############################

print("Strings PART-14:")
print("METHODS present inside object_1")
print("-"*20)
# ----------------

print(dir(object_1))

print("#"*40, end="\n\n")
#############################


print("Strings PART-15:")
print("Creating object_2")
print("-"*20)
# ----------------

object_2 = "Hello"

print("#"*40, end="\n\n")
#############################


print("Strings PART-16:")
print("DATA present inside object_2")
print("-"*20)
# ----------------

print(object_2)

print("#"*40, end="\n\n")
#############################

print("Strings PART-17:")
print("METHODS present inside object_2")
print("-"*20)
# ----------------

print(dir(object_2))

print("#"*40, end="\n\n")
#############################

print("Strings PART-18:")
print("Convert to upper case")
print("-"*20)
# ----------------

my_string = "wel come"
print("my_string:", my_string, end="\n\n")

upper_my_string = my_string.upper()
print("upper_my_string:", upper_my_string, end="\n\n")

print("#"*40, end="\n\n")
#############################

print("Strings PART-19:")
print("Convert to lower case")
print("-"*20)
# ----------------

my_string = "Wel Come"
print("my_string:", my_string, end="\n\n")

lower_my_string = my_string.lower()
print("lower_my_string:", lower_my_string)

print("#"*40, end="\n\n")
#############################

