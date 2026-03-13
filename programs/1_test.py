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