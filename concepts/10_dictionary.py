"""
Dictionary:
        - We have option to store multiple values like list of employee names
        - We can store DUPLICATE values
        - MANUALLY, We need to provide index number to each value: KEY/VALUE pair
"""

# ----------------
# How to store values in dictionary?
# ----------------
# - FOR KEYS: We can use int, float, str, tuple
# - FOR VALUES; We can store any type of values
#############################

print("Dictionary PART-1")
print("Store values")
print("-"*20)
# ----------------

my_dictionary = {
    "duration": 5,
    "course": "Python",
    "mode" : ["online", "offline"],
    "trainer": {"fname": "abc", "lname": "xyz"},
}

print(my_dictionary)

print("#"*40, end="\n\n")
#############################


print("Dictionary PART-2")
print("Access individual values using key")
print("-"*20)
# ----------------

my_dictionary = {
    "duration": 5,
    "course": "Python",
    "mode" : ["online", "offline"],
    "trainer": {"fname": "abc", "lname": "xyz"},
}

print("my_dictionary:", my_dictionary, end="\n\n")

print("Duration:", my_dictionary["duration"])
print("Course:", my_dictionary["course"])
print("Mode:", my_dictionary["mode"])
print("Trainer:", my_dictionary["trainer"])

print("#"*40, end="\n\n")
#############################

print("Dictionary PART-3")
print("Accessing only trainer")
print("-"*20)
# ----------------

my_dictionary = {
    "duration": 5,
    "course": "Python",
    "mode" : ["online", "offline"],
    "trainer": {"fname": "abc", "lname": "xyz"},
}

print("my_dictionary:", my_dictionary, end="\n\n")

print("Trainer:", my_dictionary["trainer"]) # {"fname": "abc", "lname": "xyz"}
print("Trainer Last Name:", my_dictionary["trainer"]["lname"]) # "lname": "xyz"
print("2nd character in Trainer Last Name:", my_dictionary["trainer"]["lname"][1]) # "y"

print("#"*40, end="\n\n")
#############################

print("Dictionary PART-4")
print("METHODS present inside dict class")
print("-"*20)
# ----------------

print(dir(my_dictionary))
# OR
print(dir(dict))

print("#"*40, end="\n\n")
#############################

print("Dictionary PART-5")
print("ADD/REMOVE/UPDATE methods")
print("-"*20)
# ----------------

my_dictionary = {
    "duration": 5,
    "course": "Python",
}
print("my_dictionary:", my_dictionary, end="\n\n")

# ADD/UPDATE: Procedure is same: if key present then UPDATE else ADD new
my_dictionary["location"] = "XYZ Location"
print("my_dictionary after adding new key 'location':", my_dictionary, end="\n\n")

# DELETE
my_dictionary.pop("duration")
print("my_dictionary after deleting 'duration':", my_dictionary, end="\n\n")

print("#"*40, end="\n\n")
#############################