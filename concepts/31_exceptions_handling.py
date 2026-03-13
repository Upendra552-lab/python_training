print("User defined exception class example - 1")
print("-"*20)
# ----------------

# Mandatory Step: our class should be subclass of 'Exception' class.
# OR if some classes are already subclass of 'Exception' class then
#   we can extend those classes as well. Like all builtin exception classes
#   are subclass of exception class

class MyError(Exception):
    pass


try:
    x = 10
    if x == 10:
        raise MyError
    if x > 10:
        raise MyError
    if x < 10:
        raise MyError
except MyError:
    print("Reached MyError except block")

print("#"*40, end="\n\n")
#############################

# ----------------
# About 'MyError' class
# ----------------
# - MyError' class is empty class
# - MyError' class is valid class even though it is empty-class
# - valid class means, we can use this class in try-except block
#   to handle exception. Also, except-block will understand this type
#   of exception as well.
#############################

# ----------------
# about 'raise' keyword
# ----------------
# Using 'raise' keyword we can MANUALLY generate any type of exception
# like user defined exception, builtin exception etc
#############################

print("User defined exception class example - 2")
print("-"*20)
# ----------------

# Requirement: Send some message while raising exception

class MyError(Exception):
    def __init__(self, message):
        self.message = message


try:
    x = 10
    if x == 10:
        raise MyError("Here value of x is 10 so raise MyError")
    if x > 10:
        raise MyError("Here value of x is gt 10 so raise MyError")
    if x < 10:
        raise MyError("Here value of x is lt 10 so raise MyError")
except MyError as e :
    print("Reached MyError except block and error message is:", e.message)

print("#"*40, end="\n\n")
#############################