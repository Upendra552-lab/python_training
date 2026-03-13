"""
Write 3 functions for log process activity
"""

"""
Function-1: Log_process_function() 
    - it will take one argument
    - it will read log file, extract info,
    - it will return extracted info in dictionary

Testing:
received_value = log_process_function("sample_data.txt")
print("received_value:", received_value) # output will be like  = {0: (ip, dt, url), 1: (ip, dt, url), }
"""

"""
Function-2: write_to_text_file_function()
    - it will take two arguments. i.e, 1) extracted data 2) out_file_path
    - it will write extracted data to text file

Testing:
write_to_text_file_function(extracted_data, myfile.txt)
"""


"""
Function-3: write_to_json_file_function()
    - it will take two arguments. i.e, 1) extracted data 2) out_file_path
    - it will write extracted data to json file

Testing:
write_to_json_file_function(extracted_data, out_file_path)
"""

print("Function-1: Writing log_process_function")
print("-"*20)
# ----------------

def log_process_function(input_file_path):
    # Reading from input file
    my_file_handle = open(file=input_file_path, mode="r")
    file_content = my_file_handle.readlines()
    my_file_handle.close()

    # Making dictionary
    my_dictionary = {}
    key = 0
    for each_line in file_content:
        if each_line.startswith("123"):
            sp = each_line.split()
            # print(sp)
            ip = sp[0]

            raw_date = sp[3]  # '[26/Apr/2000:00:23:48'
            start_index = 1
            end_index = raw_date.find(":")
            dt = raw_date[start_index: end_index]

            raw_url = sp[10]  # '"http://www.jafsoft.com/asctortf/"'
            url = raw_url.removeprefix('"').removesuffix('"')

            each_line_dictionary = {"IP": ip, "DATE": dt, "URL": url}
            my_dictionary[key] = each_line_dictionary
            key += 1
    return my_dictionary

print("#"*40, end="\n\n")
#############################

print("Function-1: Testing log_process_function")
print("-"*20)
# ----------------

received_data_dictionary = log_process_function("sample_data.txt")
print("received_data_dictionary:", received_data_dictionary)

print("#"*40, end="\n\n")
#############################

# ----------------
# >>> # How to get data from my_dictionary so that we can write to text file
# ----------------
# >>> my_dictionary
# {0: {'IP': 'ip', 'DATE': 'dt', 'URL': 'url'}, 1: {'IP': 'ip', 'DATE': 'dt', 'URL': 'url'}}
# >>>
# >>> for each_key in my_dictionary:
# ...     each_line_dictionary = my_dictionary[each_key] # {'IP': 'ip', 'DATE': 'dt', 'URL': 'url'}
# ...     print(each_line_dictionary["IP"], each_line_dictionary["DATE"], each_line_dictionary["URL"])
# ip dt url
# ip dt url
# >>>
#############################

print("Function-2: writing write_to_text_file_function:")
print("-"*20)
# ----------------

def write_to_text_file_function(extracted_data_dictionary, out_file_path):

    my_file_handle = open(file=out_file_path, mode="w")

    print("IP", "DATE", "URL", sep="\t", file=my_file_handle)

    for each_key in extracted_data_dictionary:
        each_line_dictionary = extracted_data_dictionary[each_key]
        ip =each_line_dictionary["IP"]
        dt =each_line_dictionary["DATE"]
        url = each_line_dictionary["URL"]
        print(ip, dt, url, sep="\t", file=my_file_handle)
    my_file_handle.close()

print("#"*40, end="\n\n")
#############################

print("Function-2: testing write_to_text_file_function:")
print("-"*20)
# ----------------

write_to_text_file_function(received_data_dictionary, "my_report_6.txt")
print("Created my_report_6.txt, Please check")

print("#"*40, end="\n\n")
#############################

print("Function-3: writing write_to_json_file_function:")
print("-"*20)
# ----------------

def write_to_json_file_function(extracted_data_dictionary, out_file_path):
    my_file_handle = open(file=out_file_path, mode="w")
    import json
    json.dump(extracted_data_dictionary, my_file_handle)
    my_file_handle.close()

print("#"*40, end="\n\n")
#############################

print("Function-3: Testing write_to_json_file_function:")
print("-"*20)
# ----------------

write_to_json_file_function(received_data_dictionary, "my_report_7.json")
print("Created 'my_report_7.json', Please check'")

print("#"*40, end="\n\n")
#############################