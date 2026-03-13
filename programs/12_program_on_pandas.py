"""
Program on pandas
"""

"""
Get data from below sources

my_report_1.txt
my_report_2.json
mydb.db
web_scraping_report.json

then
consolidate all sources content into one and produce
consolidated report in below files & database

final_report.csv
final_report.xlsx
final_report.json
final_report.xml
final_report.html
also
create new table in mydb.db and put this data in that table
"""

print("Get data from my_report_1.txt: PART-1")
print("-"*20)
# ----------------

import pandas as pd
my_report_1_df = pd.read_csv("my_report_1.txt", sep="\t") # default sep=","
print(my_report_1_df)

print("#"*40, end="\n\n")
#############################

print("Get data from my_report_2.json: PART-1")
print("-"*20)
# ----------------

import pandas as pd
my_report_2_df = pd.read_json("my_report_2.json")
print(my_report_2_df)

print("#"*40, end="\n\n")
#############################

print("Get data from my_report_2.json: PART-2")
print("Rotate")
print("-"*20)
# ----------------

my_report_2_df = my_report_2_df.transpose()
print(my_report_2_df)

print("#"*40, end="\n\n")
#############################

print("Get data from my_report_2.json: PART-3")
print("Get current column names")
print("-"*20)
# ----------------

print(my_report_2_df.columns)

print("#"*40, end="\n\n")
#############################

print("Get data from my_report_2.json: PART-4")
print("column names after renaming")
print("-"*20)
# ----------------

my_report_2_df.columns = ["IP", "DATE", "URL"]
print(my_report_2_df)

print("#"*40, end="\n\n")
#############################

print("Get data from mydb.db")
print("-"*20)
# ----------------

import sqlite3
my_db_connection = sqlite3.connect("mydb.db")

my_db_df = pd.read_sql_query("SELECT * FROM mytable", my_db_connection)
print(my_db_df)

print("#"*40, end="\n\n")
############################

# print("Get data from web_scraping_report.json")
# print("-"*20)
# # ----------------
#
# import pandas as pd
# my_web_scraping_report_df = pd.read_json("web_scraping_report.json")
# print(my_web_scraping_report_df)
#
# print("#"*40, end="\n\n")
# #############################

# ----------------
# About above block error
# ----------------
# - Since, web_scraping_report.json is not compatible
#   to bring into tabular format, using read_json() method
#   we can't read json file where read_json() expects json
#   content should be tabular data compitable
#############################

# ----------------
# Our plan
# ----------------
# - Since we want to put web-scraping_report.json
#   file into xlsx, csv files in tabular format, we will
#   normally read using 'json' library and
#   bring it to tabular data format
#############################

print("Get data from web_scraping_report.json: PART-1:")
print("reading json file content using json library")
print("-"*20)
# ----------------

my_json_file_handle = open(file="web_scraping_report.json", mode="r")

import json
json_file_content = json.load(my_json_file_handle)

my_json_file_handle.close()

print(json_file_content)

print("#"*40, end="\n\n")
#############################

# ----------------
# Our Plan
# ----------------
# Keep all values in list
#
#
# json_file_content = {
# "all_urls": ["url1", "url2"],
# "all_paragraphs": ["p1", "p2],
# "logo": "python",
# "script_tag":  {'defer': '', 'file-types': 'bz2', 'data-domain': 'python.org', 'src': 'https://an'}
# "main_paragraph": "p1",
# main_menu = ["m1", "m2"],
# "title": "t1"
# }
#
#############################

print("Get data from web_scraping_report.json: PART-2:")
print(" Keep logo in list")
print("-"*20)
# ----------------

json_file_content['LOGO'] = [ json_file_content['LOGO'] ]
print(json_file_content)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-3:")
print(" Keep all script tag attribute names in one list and values in another list")
print("-"*20)
# ----------------

# Task-1: Keep all script tag attribute names in one list
# Task-2: Keep all script tag attribute values in another list
# Task-3: delete 'SCRIPT_TAG'

# json_file_content['SCRIPT_TAG'] =  {'defer': '', 'file-types': 'bz2', 'data-domain': 'python.org', 'src': 'https://an'}

# Task-1: Keep all script tag attribute names in one list
json_file_content["ATTRIBUTE_NAMES"] = list(json_file_content['SCRIPT_TAG'].keys())

# Task-2: Keep all script tag attribute values in another list
json_file_content["ATTRIBUTE_VALUES"] = list(json_file_content['SCRIPT_TAG'].values())

# Task-3: delete 'SCRIPT_TAG'
json_file_content.pop("SCRIPT_TAG")

print(json_file_content)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-4:")
print("Keep MAIN_PARAGRAPH in list")
print("-"*20)
# ----------------

json_file_content["MAIN_PARAGRAPH"] = [ json_file_content['MAIN_PARAGRAPH'] ]

print(json_file_content)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-5:")
print("Keep Title in list")
print("-"*20)
# ----------------

json_file_content["TITLE"] = [ json_file_content['TITLE'] ]

print(json_file_content)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-6:")
print("Create dataframe class object with all the values")
print("-"*20)
# ----------------

import pandas as pd
web_scraping_report_df = pd.DataFrame(data=json_file_content.values())
print(web_scraping_report_df)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-7:")
print("Rotate the DataFrame")
print("-"*20)
# ----------------

web_scraping_report_df = web_scraping_report_df.transpose()
print(web_scraping_report_df)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-8:")
print("Rotate the DataFrame")
print("-"*20)
# ----------------

web_scraping_report_df.columns = json_file_content.keys()
print(web_scraping_report_df)

print("#"*40, end="\n\n")
#############################

# ----------------
# Merging Plan
# ----------------
# Vertical: Merge below data
# my_report_1_df
# my_report_2_df
# my_db_df

# Horizontal merge
# web_scraping_report_df
#############################

print("Get data from web_scraping_report.json: PART-9:")
print("""
# Vertical: Merge below data
# my_report_1_df
# my_report_2_df
# my_db_df
""")
print("-"*20)
# ----------------

all_in_one_df = pd.concat([my_report_1_df, my_report_2_df, my_db_df], axis=0)
print(all_in_one_df)

# axis=0 : vertical
# axis=1 : horizontal

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-10:")
print("reindex")
print("-"*20)
# ----------------

all_in_one_df = all_in_one_df.reset_index(drop=True) # drop existing index column
print(all_in_one_df)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-11:")
print("""
# Horizontal merge
# web_scraping_report_df
""")
print("-"*20)
# ----------------

all_in_one_df = pd.concat([all_in_one_df, web_scraping_report_df], axis=1)
print(all_in_one_df)

print("#"*40, end="\n\n")
#############################


print("Get data from web_scraping_report.json: PART-12:")
print("Check empty cells")
print("-"*20)
# ----------------

print(all_in_one_df.isnull())

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-13:")
print("Columnwise Total empty cells")
print("-"*20)
# ----------------

print(all_in_one_df.isnull().sum())

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-14:")
print("Total empty cells on entire data")
print("-"*20)
# ----------------

print(all_in_one_df.isnull().sum().sum())

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-15:")
print("Fill empty cells with dummy data")
print("-"*20)
# ----------------

all_in_one_df = all_in_one_df.fillna("DUMMY DATA")
print(all_in_one_df)

print("#"*40, end="\n\n")
#############################

print("Get data from web_scraping_report.json: PART-16:")
print("Write to file and database table")
print("-"*20)
# ----------------

all_in_one_df.to_csv("final_report.csv", index=False)
all_in_one_df.to_excel("final_report.xlsx", index=False)

all_in_one_df.to_json("final_report_1.json")
tmp_df = all_in_one_df.transpose()
tmp_df.to_json("final_report_2.json")

all_in_one_df.to_xml("final_report.xml")
all_in_one_df.to_html("final_report.html")

import sqlite3
my_db_connection = sqlite3.connect("mydb.db")

all_in_one_df.to_sql("final_report_table", my_db_connection, if_exists="replace")


print("""
Created below file and database table. Please check

final_report.csv
final_report.xlsx
final_report_1.json
final_report_2.json
final_report.xml
final_report.html

and also in database new table 'final_report_table' created. Please check

""")


print("#"*40, end="\n\n")
#############################