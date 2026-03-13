"""
Reading and writing a text file
"""

"""
We need to follow 3 steps
Step-1: Connect to file
Step-2: Read and Write
Step-3: Disconnect from file
"""

"""
We have functions/methods for below 3 steps
Step-1: Connect to file
    - open() function
Step-2: Read and Write
    - FOR Writing: 1) write() method 2) writelines() method 3) print() function
    - FOR Reading: 1) read() method 2) readlines() method 3) readline() method
Step-3: Disconnect from file
    - close() method
"""

# ----------------
# Modes
# ----------------
# mode 'w':
#   - Write only mode
#   - It will create new file
#   - IMPORTANT: it will erase existing file content
#
# mode 'r':
#   - Read only mode
#   - It will NOT create new file
#
# mode 'a':
#   - Write only mode
#   - It will append to existing content
#   - It will create new file only if file not present
#
# Read and Write Mode:
#   - add + to each mode to enable both read and write mode
#       which means, using same file handle we can call both
#       read() methods and write() methods
#   - example: w+, r+, a+
#############################

print("All write operations")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_file_handle = open(file=r"my_out_file.txt", mode="w")
# r-> raw string: It will keep \n\t etc. as it is.

# Step-2: Write
# ----------------

# Our Data
x = 10
y = "Python"

# 1) write() method: We can pass SINGLE value in string
my_file_handle.write(str(x) + "\n")
my_file_handle.write(y + "\n")

# 2) writelines() method: We can pass MULTIPLE values in list/tuple/any-collection
my_list = [str(x) + "\n", y + "\n"]
my_file_handle.writelines(my_list)

# 3) print() function: We can pass MULTIPLE values
print(x, y, 20, "Java", sep="\n", file=my_file_handle)
# file=my_file_handle : Now print will write to file
# No need to convert 'x' and 20 to string
# sep="\n" : put \n between each values

# Step-3: Disconnect from file
# ----------------
my_file_handle.close()

print("Created 'my_out_file.txt' file. Please check'")

print("#"*40, end="\n\n")
#############################

print("Reading from file: 1) read() method")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ----------------
# read() method: it will read entire file content and return entire file content
# in ONE-STRING
file_content = my_file_handle.read()
print("file_content=", file_content, sep="\n", end="\n\n")

print("file_content in raw format=", repr(file_content), sep="\n", end="\n\n")

# Step-3: Disconnect from file
# ----------------
my_file_handle.close()

print("#"*40, end="\n\n")
#############################

print("Reading from file: 2) readlines() method")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ----------------
# readlines() method: it will read entire file content and return entire file content
# in ONE-LIST
file_content = my_file_handle.readlines()
print("file_content=", file_content, sep="\n", end="\n\n")

# Step-3: Disconnect from file
# ----------------
my_file_handle.close()

print("#"*40, end="\n\n")
#############################

print("Reading from file: 3) readline() method")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ----------------
# readline() method: it will read one line

file_content = my_file_handle.readline()
print("1st line: ", file_content)

file_content = my_file_handle.readline()
print("2nd line: ", file_content)

file_content = my_file_handle.readline()
print("3rd line: ", file_content)

# Step-3: Disconnect from file
# ----------------
my_file_handle.close()

print("#"*40, end="\n\n")
#############################


print("Reading from file: 4) for-loop to read line by line")
print("-"*20)
# ----------------

# Step-1: Connect to file
# ----------------
my_file_handle = open(file=r"my_out_file.txt", mode="r")

# Step-2: Read
# ----------------
# In each iteration, it will read one line
for each_line in my_file_handle:
    print("Each Line: ", each_line)

# Step-3: Disconnect from file
# ----------------
my_file_handle.close()

print("#"*40, end="\n\n")
#############################