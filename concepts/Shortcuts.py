# ----------------
# FEW SHORTCUTS for Identifiers
# ----------------
# \d -> use this to tell any ONE digit between 0 to 9
# \D -> use this to tell any ONE character except digit
# . -> use this to tell any ONE any character or some character
# \s -> use this to tell one space
# \S -> use this to tell any ONE any character except space
# \w -> use this to tell any one character in this group of characters [a-zA-Z0-9_]
# \W -> use this to tell any one character excluding characters in this group  [a-zA-Z0-9_]
#############################

# ----------------
# Modifiers
# ----------------
# * -> use this to tell 0 or more times
# + -> use this to tell 1 or more times
# ? -> use this to tell 0 or 1 time
#############################

# ----------------
# Quantifiers with an example
# ----------------
# \d{3} -> exactly 3 numbers
# \d{1,3} -> minimum 1 digit, maximum 3 digits
#############################

# ----------------
# CUSTOM Identifiers
# - if we don't have shortcut for our required identifier then
#   we can create CUSTOM identifiers
# ----------------
# CUSTOM Identifiers Examples:
#   [a-z] -> any one lower case letter
#  [0-5] -> any one digit between, 0 to 5
# [A-Z] -> any one upper case letter
# [a5A_9] -> any one character in this group. That is
#       that character can be 'a'
#           OR
#       that character can be '5'
#           OR
#       that character can be 'A'
#           OR
#       that character can be '_'
#           OR
#       that character can be '9'
#
# (read) -> exact word 'read'
# [read] -> any one character in this group of characters
#############################

# ----------------
# Examples on modifiers (*, +, ?)
# ----------------
# [0-5]+  -> one or more digits in this group
# \d+ -> one or more any digit
# a+ -> one or more 'a'
# b? -> one time or zero time 'b'
# c* -> 0 or more times 'c'
# [a-z]* -> any lowercase letters, 0 or more times
#############################