"""
Getting website data

Library: requests
Library Documentation: https://pypi.org/project/requests/
"""
print("Getting website data and print")
print("-"*20)
# ----------------

import requests

response = requests.get("http://www.python.org")
website_content = response.text
print(website_content)

print("#"*40, end="\n\n")
#############################

