"""
In program, we are accessing rest api developed in
13_program_on_rest_api_release_1.py.

IMPORTANT:
Before running this program.
Please make sure run 13_program_on_rest_api_release_1.py

We have 3 APIs developed in 13_program_on_rest_api_release_1.py,
In this program, we are accessing all 3 REST APIs

API Endpoints are

http://127.0.0.1:5000/myrestapi1
http://127.0.0.1:5000/myrestapi2
http://127.0.0.1:5000/myrestapi3
"""

print("Accessing 'myrestapi1':")
print("-"*20)
# ----------------

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi1")
    rest_api_1_data = api_response.json()
    print(rest_api_1_data)
except Exception as e:
    print("Not able to access 'myrestapi1': ", e, sep="\n", end="\n\n")
    print("""
    Not able to access 'myrestapi1'. 
    Before running this program,
    Please make sure to run 13_program_on_rest_api_release_1.py
    """)
    exit() # Manual end the program execution

print("#"*40, end="\n\n")
#############################

print("Accessing 'myrestapi2':")
print("-"*20)
# ----------------

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi2")
    rest_api_2_data = api_response.json()
    print(rest_api_2_data)
except Exception as e:
    print("Not able to access 'myrestapi2': ", e, sep="\n", end="\n\n")
    print("""
    Not able to access 'myrestapi2'. 
    Before running this program,
    Please make sure to run 13_program_on_rest_api_release_1.py
    """)
    exit() # Manual end the program execution

print("#"*40, end="\n\n")
#############################

print("Accessing 'myrestapi3':")
print("-"*20)
# ----------------

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi3")
    rest_api_3_data = api_response.json()
    print(rest_api_3_data)
except Exception as e:
    print("Not able to access 'myrestapi3': ", e, sep="\n", end="\n\n")
    print("""
    Not able to access 'myrestapi3'. 
    Before running this program,
    Please make sure to run 13_program_on_rest_api_release_1.py
    """)
    exit() # Manual end the program execution

print("#"*40, end="\n\n")
#############################

print("rest-api-1 to files and new table in database:")
print("-"*20)
# ----------------

try:
    import requests
    api_response = requests.get("http://127.0.0.1:5000/myrestapi1")
    rest_api_1_data = api_response.json()

    import pandas as pd
    my_api_df = pd.DataFrame(rest_api_1_data, columns=["IP", "DATE", "URL"])
    # print(my_api_df)

    # Write to data_from_rest_api.csv
    my_api_df.to_csv("data_from_rest_api.csv", index=False)

    import sqlite3
    my_db_connection = sqlite3.connect("mydb.db")
    my_api_df.to_sql("data_from_rest_api_table", my_db_connection, if_exists="replace")

    print("""Data written from rest api to 
    data_from_rest_api.csv
    and new table in database data_from_rest_api_table.
    Please check both
    """)

except Exception as e:
    print("Not able to access 'myrestapi3': ", e, sep="\n", end="\n\n")
    print("""
    Not able to access 'myrestapi3'. 
    Before running this program,
    Please make sure to run 13_program_on_rest_api_release_1.py
    """)
    exit() # Manual end the program execution

print("#"*40, end="\n\n")
#############################