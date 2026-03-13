"""
Get data from sample_data.txt

then

extract
IP
DATE
URL
using regular expression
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

print("Check only whether the line is starting IP address or not")
print("-"*20)
# ----------------

import re

for each_line in file_content:
    match_result = re.match(r'\d\d\d\.\d\d\d\.\d\d\d\.\d\d\d',each_line)
    # OR
    match_result = re.match(r'\d{3}\.\d{3}\.\d{3}\.\d{3}', each_line)
    # OR
    match_result = re.match(r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}', each_line)

    print("Each Line:", each_line)
    print("Match Result:", match_result, end='\n\n')
    print("-------------------")

# COMMENT
r"""

Regular expression Identifiers:
-----------
\d -> use this to tell one digit
. -> use this to tell any one any character
\. -> use this to tell strctly DOT, not any character
-----------

Quantifiers
-----------
\d{3} -> Means, \d 3 times
\d{1,3} -> Means, \d can be be 1 time or 2 times or 3 times
-----------

"""

print("#"*40, end="\n\n")
#############################

print("Extract IP")
print("-"*20)
# ----------------

import re

for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        print(ip)

# COMMENT
r"""
put () to IP address to capture
This is called grouping
each group will be having index numbers starting with 1
"""

print("#"*40, end="\n\n")
#############################


print("Extract IP, DATE")
print("-"*20)
# ----------------

import re

for each_line in file_content:
    match_result = re.match(r'(\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}).*(\d{2}/[a-zA-Z]{3}/\d{4})', each_line)
    if match_result is not None:
        ip = match_result.group(1)
        dt = match_result.group(2)
        print(ip, dt)

# COMMENT
r"""

Pattern for date: 26/Apr/2000

26
---
\d\d # Exactly 2 digits
\d{2} # Exactly 2 digits
[0-9][0-9] # Exactly 2 digits
[0-9]{2} # Exactly 2 digits
\d[0-9] # Exactly 2 digits
[0-9]\d # Exactly 2 digits

\d{1,2} # minimum 1 digit and maximum 2 digits
[0-9]{1,2} # minimum 1 digit and maximum 2 digits
\d?\d # minimum 1 digit and maximum 2 digits
[0-9]?[0-9] # minimum 1 digit and maximum 2 digits
\d?[0-9] # minimum 1 digit and maximum 2 digits
[0-9]?\d # minimum 1 digit and maximum 2 digits
---

Apr
---
[A-Z][a-z][a-z]
# OR
[A-Z][a-z]{2}
# OR
[a-zA-Z]{3}
# OR
(Jan|Feb|Mar|Apr)
---

"""

print("#"*40, end="\n\n")
#############################

print("Extract IP, DATE, URL")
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

# COMMENT
r"""

Prepare custom identifier for URL

http://search.netscape.com/Computers/Data_Formats/Document/Text/RTF

custom identifier for URL:
http[s]?://[a-z.A-Z_/]+


http[s]? -> s is optional
https? -> s is optional
(https)? -> exact word 'https' is optional
[https]? -> any one character in this group, that too optional
            other way to say, if present then any one character in this group
            will be present else 0 occurance

"""

print("#"*40, end="\n\n")
#############################