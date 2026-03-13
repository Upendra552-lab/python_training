"""
Get data from sample_data.txt

then

extract
IP
DATE
URL
using regular expression

then
send this extracted data to database
"""

"""
How to communicate with databases using python?
- we have libraries for each database

like
python-program  <-communicate using library->  any databases(SQL/No-SQL)

Example: 
python-program  <-communicate using library oracledb->  oracle database
python-program  <-communicate using library mysql-connector-python->  mysql database
python-program  <-communicate using library sqlite3->  sqlite database
"""

"""
We need one database
- We can use SQLIte database
"""

"""
How to install/create sqlite database?

2 ways, we can create sqlite database
1-way: install sqlite database software
2-way: WITHOUT installing sqlite database software,
    using python library 'sqlite3', we can create and communicate
    with sqlite database
"""

"""
About sqlite database
- sqlite database is light weight database
- sqlite database is not running any database server
- sqlite database is just one file, on that file we can all SQL queries
- Since sqlite database is just one file, we CAN'T access through network
- Since sqlite database is just one file, python library 'sqlite3' will create
that db file

IMPORTANT: using python-library, we can't install/run databases which runs server, 
To install/run any databases then we may need to write separate python which
uses something like telnet/ssh to login to db box, create database/credentials etc
"""

print("Create database and table")
print("-"*20)
# ----------------

import sqlite3

print("Create/connect to database mydb.db")
my_db_connection = sqlite3.connect("mydb.db")
print("Done\n")

print("Create cursor")
my_db_cursor = my_db_connection.cursor()
print("Done\n")

print("Create table if not present")
my_query = """
create table if not exists mytable (
IP varchar(100),
DATE varchar(100),
URL varchar(100)
)
"""
my_db_cursor.execute(my_query)
print("Done\n")

print("#"*40, end="\n\n")
#############################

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

import re

for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4}).*(http[s]?://[a-z.A-Z_/]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        print(ip, dt, url)

print("#"*40, end="\n\n")
#############################

print("Extract IP, DATE, URL and write to database")
print("-"*20)
# ----------------

import re

for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4}).*(http[s]?://[a-z.A-Z_/]+)', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        url = match_result.group(3)
        my_query = f"insert into mytable values ('{ip}', '{dt}', '{url}')"
        print("Executing Query:", my_query)
        my_db_cursor.execute(my_query)
        print("One record inserted\n")

my_db_connection.commit()
print("All records are inserted. Please check database")

print("#"*40, end="\n\n")
#############################

print("Get data from database")
print("-"*20)
# ----------------

my_query = "select * from mytable"
my_db_cursor.execute(my_query)
my_db_result = my_db_cursor.fetchall()
my_db_connection.close()

print(my_db_result)

print("#"*40, end="\n\n")
#############################