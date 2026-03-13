"""
In program, we are accessing rest api developed in
15_program_on_rest_api_release_2.py.

IMPORTANT:
Before running this program.
Please make sure run 15_program_on_rest_api_release_2.py

We have 4 APIs developed in 15_program_on_rest_api_release_2.py,
In this program, we are accessing all 4 REST APIs

API Endpoints are

http://127.0.0.1:5000/myrestapi1
    - This is for getting existing records

http://127.0.0.1:5000/myrestapi2
    - This is for getting existing records

http://127.0.0.1:5000/myrestapi3
    - This is for getting existing records

http://127.0.0.1:5000/myrestapi4
    - This is for adding new record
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
    Please make sure to run 15_program_on_rest_api_release_2.py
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
    Please make sure to run 15_program_on_rest_api_release_2.py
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
    Please make sure to run 15_program_on_rest_api_release_2.py
    """)
    exit() # Manual end the program execution

print("#"*40, end="\n\n")
#############################

print("Accessing 'myrestapi4':")
print("-"*20)
# ----------------

try:
    import requests
    api_response = requests.post("http://127.0.0.1:5000/myrestapi4",
                                 json={"IP": "192.168.1.3", "DATE": "13/Mar/2026", "URL":"www.mywebsite.com"}
                                 )
    rest_api_1_data = api_response.json()
    print(rest_api_1_data)
except Exception as e:
    print("Not able to access 'myrestapi4': ", e, sep="\n", end="\n\n")
    print("""
    Not able to access 'myrestapi4'. 
    Before running this program,
    Please make sure to run 15_program_on_rest_api_release_2.py
    """)
    exit() # Manual end the program execution

print("#"*40, end="\n\n")
#############################