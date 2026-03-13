"""
Webscraping using BeautifulSoup
Library: BeautifulSoup4
Library Documentation: https://pypi.org/project/beautifulsoup4/
"""

"""
Problem Statement:

Task-1. Get website title
Task-2. Get 1st script tag attributes
Task-3. Get top menu items
Task-4. Get all paragraphs
Task-5. Get all urls

then produce webscraping_report.json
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

print("Create object of beautifulsoup class and store website content inside that object")
print("-"*20)
# ----------------

from bs4 import BeautifulSoup
soup = BeautifulSoup(website_content, "html.parser")
print(soup)

print("#"*40, end="\n\n")
#############################


print("prettify: Neat Display")
print("-"*20)
# ----------------

print(soup.prettify())

print("#"*40, end="\n\n")
#############################

print("Complete website data")
print("-"*20)
# ----------------

print(soup.get_text())

print("#"*40, end="\n\n")
#############################

print("Task-1. Get website title: PART-1")
print("1st title tag in entire website data")
print("-"*20)
# ----------------

print(soup.title) # <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
#############################

print("Task-1. Get website title: PART-2")
print("1st title tag in within head tag")
print("-"*20)
# ----------------

print(soup.head.title) # <title>Welcome to Python.org</title>

print("#"*40, end="\n\n")
#############################

print("Task-1. Get website title: PART-3")
print("1st title tag in within head tag content")
print("-"*20)
# ----------------

final_title_tag_text = soup.head.title.text
print(final_title_tag_text) # Welcome to Python.org

print("#"*40, end="\n\n")
#############################

print("Task-2. Get 1st script tag attributes: PART-1")
print("-"*20)
# ----------------

final_script_tag_attributes = soup.head.script.attrs
print(final_script_tag_attributes)

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-1")
print("-"*20)
# ----------------

reduced_content_1 = soup.body.div
print(reduced_content_1)

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-2")
print("-"*20)
# ----------------

reduced_content_2 = reduced_content_1.header
print(reduced_content_2)

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-3")
print("-"*20)
# ----------------

reduced_content_3 = reduced_content_2.div
print(reduced_content_3)

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-4")
print("-"*20)
# ----------------

all_div_tags_list = reduced_content_3.find_all('div')
print(all_div_tags_list)

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-5")
print("print each div tag")
print("-"*20)
# ----------------

for each_div_tag in all_div_tags_list:
    print("Each Div Tag:", each_div_tag, end="\n\n")

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-6")
print("Take last div tag")
print("-"*20)
# ----------------

last_div_tag = all_div_tags_list[-1]
print(last_div_tag)

print("#"*40, end="\n\n")
#############################

print("Task-2.1. 1st paragraph: PART-7")
print("Take last div tag paragraph text")
print("-"*20)
# ----------------

final_last_paragraph_text = last_div_tag.p.text
print(final_last_paragraph_text)

print("#"*40, end="\n\n")
#############################

print("Task-2.2. main logo: PART-1")
print("take 1st div")
print("-"*20)
# ----------------


first_div_tag = reduced_content_3.div
print(first_div_tag)

print("#"*40, end="\n\n")
#############################

print("Task-2.2. main logo: PART-2")
print("take img tag")
print("-"*20)
# ----------------

img_tag = first_div_tag.img
print(img_tag)

print("#"*40, end="\n\n")
#############################

print("Task-2.2. main logo: PART-3")
print("take logo text")
print("-"*20)
# ----------------

final_logo_text = img_tag.get('alt')
print(final_logo_text)

print("#"*40, end="\n\n")
#############################

print("Task-2.3. main menu: PART-1")
print("Reducing content")
print("-"*20)
# ----------------

reduced_content_4 = reduced_content_3.nav
print(reduced_content_4)

print("#"*40, end="\n\n")
#############################

print("Task-2.3. main menu: PART-2")
print("Reducing content")
print("-"*20)
# ----------------

reduced_content_5 = reduced_content_4.ul
print(reduced_content_5)

print("#"*40, end="\n\n")
#############################

print("Task-2.3. main menu: PART-3")
print("find all <li> tags")
print("-"*20)
# ----------------

all_li_tags = reduced_content_5.find_all('li')
print(all_li_tags)

print("#"*40, end="\n\n")
#############################

print("Task-2.3. main menu: PART-4")
print("all menu and submenu items")
print("-"*20)
# ----------------

all_menu_sub_menu_items = []
for each_li_tag in all_li_tags:
    menu_name = each_li_tag.a.text
    all_menu_sub_menu_items.append(menu_name)

print(all_menu_sub_menu_items)

print("#"*40, end="\n\n")
#############################

print("Task-2.3. main menu: PART-5")
print("final main menu items")
print("-"*20)
# ----------------

final_main_menu_items = []
for each_li_tag in all_li_tags:
    if each_li_tag.get('id') is not None:
        menu_name = each_li_tag.a.text
        final_main_menu_items.append(menu_name)

print(final_main_menu_items)

print("#"*40, end="\n\n")
#############################


print("Task-4. Get all paragraphs: PART-1")
print("-"*20)
# ----------------

all_paragraph_tags = soup.find_all('p')
print(all_paragraph_tags)

print("#"*40, end="\n\n")
#############################

print("Task-4. Get all paragraphs: PART-2")
print("-"*20)
# ----------------

final_paragraph_content = [each_p_tag.text       for each_p_tag  in  all_paragraph_tags]
print(final_paragraph_content)

# - It will starts with for-loop
# - every iteration, it will execute statement/expression provided in left of for-loop
# - result of expression will be added to new list
# This is called LIST COMPREHENSION
# similarly, DICTIONARY/SET/TUPLE comprehension

print("#"*40, end="\n\n")
#############################

print("Task-5. Get all urls: PART-1")
print("-"*20)
# ----------------

all_anchor_tags = soup.find_all('a')
print(all_anchor_tags)

print("#"*40, end="\n\n")
#############################

print("Task-5. Get all urls: PART-2")
print("-"*20)
# ----------------

all_urls = [each_a_tag.get('href')  for each_a_tag in all_anchor_tags]
print(all_urls)

print("#"*40, end="\n\n")
#############################

print("Task-5. Get all urls: PART-3")
print("-"*20)
# ----------------

final_all_urls = [each_url   for each_url in all_urls   if each_url.startswith('http')]
print(final_all_urls)

# - It will starts with for-loop
# - every iteration, it will check the condition provided in right-side of the for-loop
#   if condition true then
#       -it will execute statement/expression provided in left of for-loop
#   if condition false then
#       - it will go for next iteration
# - result of expression will be added to new list

print("#"*40, end="\n\n")
#############################

print("Making Dictionary:")
print("-"*20)
# ----------------

my_dictionary = {
"ALL_URLS": final_all_urls,
"ALL_PARAGRAPHS": final_paragraph_content,
"LOGO": final_logo_text,
"SCRIPT_TAG": final_script_tag_attributes,
 "MAIN_PARAGRAPH": final_last_paragraph_text,
"MAIN_MENU": final_main_menu_items,
    "TITLE": final_title_tag_text
}
print(my_dictionary)

print("#"*40, end="\n\n")
#############################

print("Writing web_scraping_report.json")
print("-"*20)
# ----------------

my_json_file_handle = open(file="web_scraping_report.json", mode="w")

import json
json.dump(my_dictionary, my_json_file_handle)
my_json_file_handle.close()

print("Created 'web_scraping_report.json', Please check the file")

print("#"*40, end="\n\n")
#############################