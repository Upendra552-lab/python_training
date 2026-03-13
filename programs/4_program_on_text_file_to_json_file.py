"""
Get data from sample_data.txt

then

extract
IP
DATE
URL

then
make dictionary with extracted data
then
write to my_report_4.json

Expected my_dictionary
{
    0 : { "IP" : '123.123.123.123',  "DATE" : '26/Apr/2000', "URL" : 'http://www.jafsoft.com/asctortf/' },
    1 : { "IP" : '123.123.123.123',  "DATE" : '26/Apr/2000', "URL" : 'http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF' },
    2 : { "IP" : '123.123.123.123',  "DATE" : '26/Apr/2000', "URL" : 'http://www.jafsoft.com/asctortf/' },
    3 : { "IP" : '123.123.123.123',  "DATE" : '26/Apr/2000', "URL" : 'http://www.jafsoft.com/asctortf/' },
    4 : { "IP" : '123.123.123.123',  "DATE" : '26/Apr/2000', "URL" : 'http://www.jafsoft.com/asctortf/' },
    5 : { "IP" : '123.123.123.123',  "DATE" : '26/Apr/2000', "URL" : 'http://www.jafsoft.com/asctortf/' },
}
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

print("Extract IP, DATE, URL and print")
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

        raw_url = sp[10] # '"http://www.jafsoft.com/asctortf/"'
        url = raw_url.removeprefix('"').removesuffix('"')
        print(ip, dt, url, sep="\t")


print("#"*40, end="\n\n")
#############################

# ----------------
# >>> # Our Plan
# ----------------
# >>> # How to prepare dictionary?
#
# >>> my_dictionary = {}
#
# >>> # 1st iteration
# >>> each_line_dictionary = {"IP": 'ip', "DATE": 'dt', "URL":'url'}
# >>> my_dictionary[0] = each_line_dictionary
# >>> my_dictionary
# {0: {'IP': 'ip', 'DATE': 'dt', 'URL': 'url'}}
#
# >>> # 2nd iteration
# >>> each_line_dictionary = {"IP": 'ip', "DATE": 'dt', "URL":'url'}
# >>> my_dictionary[1] = each_line_dictionary
# >>> my_dictionary
# {0: {'IP': 'ip', 'DATE': 'dt', 'URL': 'url'}, 1: {'IP': 'ip', 'DATE': 'dt', 'URL': 'url'}}
# >>>
#############################

print("Extract IP, DATE, URL and making dictionary")
print("-"*20)
# ----------------
my_dictionary = {}
key = 0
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

        each_line_dictionary = {"IP": ip, "DATE": dt, "URL": url}
        my_dictionary[key] = each_line_dictionary
        key += 1

print(my_dictionary)

print("#"*40, end="\n\n")
#############################

print("Write to my_report_4.json file")
print("-"*20)
# ----------------

my_json_file_handle = open(file=r"my_report_4.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle) # dump() is write method

my_json_file_handle.close()

print("Created my_report_4.json file. Please check")

print("#"*40, end="\n\n")
#############################

print("Reading from my_report_4.json file")
print("-"*20)
# ----------------

my_json_file_handle = open(file=r"my_report_4.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle) # load() is read() method

my_json_file_handle.close()

print("json_file_content:", json_file_content, end="\n\n")

print("type of json_file_content:", type(json_file_content), end="\n\n")

print("#"*40, end="\n\n")
#############################