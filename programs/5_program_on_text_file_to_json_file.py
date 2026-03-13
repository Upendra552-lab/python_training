"""
Get data from my_report_1.txt

then

extract
IP
DATE
URL

then
make dictionary with extracted data
then
write to my_report_5.json

Expected my_dictionary
{
    "IP" : ['123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123', '123.123.123.123'],
    "DATE" : ["'26/Apr/2000'", '26/Apr/2000', '26/Apr/2000', '26/Apr/2000', '26/Apr/2000', '26/Apr/2000']
    "URL": ['http://www.jafsoft.com/asctortf/' , 'http://www.jafsoft.com/asctortf/' , 'http://www.jafsoft.com/asctortf/' , 'http://www.jafsoft.com/asctortf/' , 'http://www.jafsoft.com/asctortf/' , 'http://www.jafsoft.com/asctortf/' ]
}
"""

print("Get data from my_report_1.txt")
print("-"*20)
# ----------------

my_in_file_handle = open(file=r"my_report_1.txt", mode="r")
file_content = my_in_file_handle.readlines()
my_in_file_handle.close()

print(file_content)

print("#"*40, end="\n\n")
#############################

print("Remove 1st value from file_content")
print("-"*20)
# ----------------

file_content = file_content[1:]
print(file_content)

print("#"*40, end="\n\n")
#############################

print("print each line")
print("-"*20)
# ----------------

for each_line in file_content:
    print("Each Line: ", each_line)
    print("Each Line in raw format: ", repr(each_line), end="\n\n")
    print("---------------")

print("#"*40, end="\n\n")
#############################

print("separate each line data to individual values")
print("-"*20)
# ----------------

for each_line in file_content:
    # Data is like : '123.123.123.123\t26/Apr/2000\thttp://www.jafsoft.com/asctortf/\n'
    sp = each_line.split("\t")
    print("Each Line Split: ", sp)

print("#"*40, end="\n\n")
#############################

print("Keeping all data in separate lists")
print("-"*20)
# ----------------

ips_list = []
dates_list = []
urls_list = []
for each_line in file_content:
    # Data is like : '123.123.123.123\t26/Apr/2000\thttp://www.jafsoft.com/asctortf/\n'
    sp = each_line.split("\t")
    # print("Each Line Split: ", sp) # ['123.123.123.123', '26/Apr/2000', 'http://www.jafsoft.com/asctortf/\n']
    ips_list.append(sp[0])
    dates_list.append(sp[1])
    url = sp[2].strip() # removes extract space, \n, \t etc
    urls_list.append(url)

print("ips_list: ", ips_list)
print("dates_list: ", dates_list)
print("urls_list: ", urls_list)

print("#"*40, end="\n\n")
#############################

print("Making Dictionary")
print("-"*20)
# ----------------

my_dictionary = {
    "IP": ips_list,
    "DATE": dates_list,
    "URL": urls_list
}
print(my_dictionary)

print("#"*40, end="\n\n")
#############################

print("Write to my_report_5.json file")
print("-"*20)
# ----------------

my_json_file_handle = open(file=r"my_report_5.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle) # dump() is write method

my_json_file_handle.close()

print("Created my_report_5.json file. Please check")

print("#"*40, end="\n\n")
#############################

print("Reading from my_report_5.json file")
print("-"*20)
# ----------------

my_json_file_handle = open(file=r"my_report_5.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle) # load() is read() method

my_json_file_handle.close()

print("json_file_content:", json_file_content, end="\n\n")

print("type of json_file_content:", type(json_file_content), end="\n\n")

print("#"*40, end="\n\n")
#############################