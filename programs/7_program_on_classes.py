"""
When to choose to write class?
    - if we want to write more than one function for any task
    then we need to use class

Example: for log process tasks, we need to provide below functionalities
1. extract_info
2. write_to_text
3. write_to_json
So, here we want to write more than one function for one task so, we need use/write class
"""

"""
How we need to use our LogProcessClass?

Example:

l1 = LogProcessClass("sample_data.txt")

extracted_all_info = l1.extract_all_info()
print(extracted_all_info) # {0:(ip, dt, url), 1()}
l1.write_to_text_file("my_report_10.txt")
l1.write_to_json_file("my_report_11.json")

"""

print("Writing 'LogProcessClass':")
print("-"*20)
# ----------------

class LogProcessClass:
    def __init__(self, input_file_path):
        # OPTION-1 : keep file path inside object
        # self.input_file_path = input_file_path

        # OPTION-2: read file content, and keep file content inside object
        # NOTE: We need to keep inside object, because we need to access
        # file_content in other methods as well
        my_file_handle = open(file=input_file_path, mode="r")
        self.file_content = my_file_handle.readlines()
        my_file_handle.close()

    def extract_info(self):
        my_dictionary = {}
        key = 0
        for each_line in self.file_content:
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

    def write_to_text_file(self, output_file_path):
        # Get data
        data_dictionary = self.extract_info()

        my_file_handle = open(file=output_file_path, mode="w")

        print("IP", "DATE", "URL", sep="\t", file=my_file_handle)

        for each_key in data_dictionary:
            each_line_dictionary = data_dictionary[each_key]
            ip = each_line_dictionary["IP"]
            dt = each_line_dictionary["DATE"]
            url = each_line_dictionary["URL"]
            print(ip, dt, url, sep="\t", file=my_file_handle)
        my_file_handle.close()

    def write_to_json_file_function(self, out_file_path):
        # Get data
        data_dictionary = self.extract_info()

        my_file_handle = open(file=out_file_path, mode="w")
        import json
        json.dump(data_dictionary, my_file_handle)
        my_file_handle.close()

print("#"*40, end="\n\n")
#############################

print("Testing LogProcessClass")
print("-"*20)
# ----------------

l1 = LogProcessClass("sample_data.txt")
extracted_all_info = l1.extract_info()
print("extracted_all_info", extracted_all_info, end="\n\n")

l1. write_to_text_file("my_report_8.txt")
l1.write_to_json_file_function("my_report_9.json")

print("""Created below files, Please chek
my_report_8.txt
my_report_9.json""")

print("#"*40, end="\n\n")
#############################