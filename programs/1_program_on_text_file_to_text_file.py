"""
Get data from sample_data.txt

then

extract
IP
DATE
URL

then
write extracted information to my_report_1.txt

Expected content in my_report_1.txt file
        IP                          DATE                            URL
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
123.123.123.123         26/Apr/2000         http://www.jafsoft.com/asctortf/
"""

print("Get data from sample_data.txt")
print("-"*20)
# ----------------

my_file_handle = open(file=r"sample_data.txt", mode="r")
file_content = my_file_handle.readlines()
my_file_handle.close()

print(file_content)

print("#"*40, end="\n\n")
#############################

print("JUST access individual line and print")
print("-"*20)
# ----------------

for each_line in file_content:
    print("Each Line:", each_line)

print("#"*40, end="\n\n")
#############################

print("type of each line")
print("-"*20)
# ----------------

for each_line in file_content:
    print("Type of Each Line:", type(each_line))

print("#"*40, end="\n\n")
#############################

print("Filter only IP address line and print")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        print("Each Line:", each_line)

print("#"*40, end="\n\n")
#############################

print("Extract IP: 1-WAY : PARTIALLY IMPLEMENTED")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        ip =each_line[0 : 15]
        print(ip)

print("#"*40, end="\n\n")
#############################

# ----------------
# Learning 'find()' method
# ----------------
# >>> # Feature-1
# >>> my_string = "WEL COME"
# >>> my_string.find("E") # Returns, indexe of 1st occurance of 'E'
# 1
# >>> # Feature-2
# >>> my_string = "WEL COME"
# >>> my_string.find("E", 3) # Start from index-3, instead of index-0
# 7
# >>> # Feature-3
# >>> my_string = "WEL COME"
# >>> my_string.find("COME") # Returns index of 1st character i.e, 'C'
# 4
# >>> # Feature-4
# >>> my_string = "WEL COME"
# >>> my_string.find("XYZ") # Returns -1 i not present
#############################

print("Extract IP: 2-WAY")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        start_index = 0
        end_index = each_line.find(" ") # find 1st space index
        ip =each_line[start_index : end_index]
        print(ip)

print("#"*40, end="\n\n")
#############################

# ----------------
# >>> # Learning split() method
# ----------------
# >>> # Feature-1
# ...
# >>> my_string = "WEL COME"
# >>> my_string.split() # by default, split by space
# ['WEL', 'COME']
# >>> # Feature-2
# >>> my_string.split("CO") # by default, split by space
# ['WEL ', 'ME']
# >>>
#############################

print("Extract IP: 3-WAY")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        sp = each_line.split()
        # print(sp)
        ip = sp[0]
        print(ip)

print("#"*40, end="\n\n")
#############################


print("Extract IP, DATE: 1-WAY")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        start_index = 0
        end_index = each_line.find(" ") # find 1st space index

        ip =each_line[start_index : end_index]

        start_index = each_line.find("[")
        start_index = start_index + 1
        end_index = each_line.find(":")
        dt = each_line[start_index : end_index]

        print(ip, dt)

print("#"*40, end="\n\n")
#############################

print("Extract IP, DATE: 2-WAY")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        sp = each_line.split()
        # print(sp)
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:48'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index : end_index]

        print(ip, dt)

print("#"*40, end="\n\n")
#############################

print("Extract IP, DATE: 1-WAY")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        start_index = 0
        end_index = each_line.find(" ") # find 1st space index

        ip =each_line[start_index : end_index]

        start_index = each_line.find("[")
        start_index = start_index + 1
        end_index = each_line.find(":")
        dt = each_line[start_index : end_index]

        print(ip, dt)

print("#"*40, end="\n\n")
#############################

print("Extract IP, DATE: 2-WAY")
print("-"*20)
# ----------------

for each_line in file_content:
    if each_line.startswith("123"):
        sp = each_line.split()
        # print(sp)
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:48'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index : end_index]

        print(ip, dt)

print("#"*40, end="\n\n")
#############################

print("Extract IP, DATE, URL and write to my_report_1.txt")
print("-"*20)
# ----------------

my_out_file_handle = open(file="my_report_1.txt", mode="w")

print("IP", "DATE", "URL", sep="\t", file=my_out_file_handle)

for each_line in file_content:
    if each_line.startswith("123"):
        sp = each_line.split()
        # print(sp)
        ip = sp[0]

        raw_date = sp[3] # '[26/Apr/2000:00:23:48'
        start_index = 1
        end_index = raw_date.find(":")
        dt = raw_date[start_index : end_index]

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        url = raw_url.removeprefix('"').removesuffix('"')
        print(ip, dt, url, sep="\t", file=my_out_file_handle)

my_out_file_handle.close()

print("Created 'my_report_1.txt' file, Please check'")

print("#"*40, end="\n\n")
#############################
