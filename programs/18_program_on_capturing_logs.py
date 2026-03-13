"""
logging: Use logging library to capture log to file
Documentation: https://docs.python.org/3/library/logging.html
"""

print("Configuring logger")
print("-"*20)
# ----------------

import logging
logging.basicConfig(filename='my_logfile.log',
                    filemode='w',
                    level=logging.DEBUG,
                    format="%(levelname)s : %(filename)s : %(asctime)s : %(message)s"
                    )

my_logger = logging.getLogger("my_logger")

print("""Configuring my_logger is done. 
Now we can use my_logger to capture log to file""")

print("#"*40, end="\n\n")
#############################

print("Writing test messages to file")
print("-"*20)
# ----------------

my_logger.info("This is a test message")
my_logger.warning("This is a warning message")
my_logger.error("This is a error message")
my_logger.critical("This is a critical message")
my_logger.debug("This is a debug message")

print("Test messages written to file. Please check 'my_logfile.log'.")

print("#"*40, end="\n\n")
#############################

print("Capturing log of below sample code")
print("-"*20)
# ----------------
my_logger.info("Start of the program")
try:
    my_logger.info("Reached try-block")
    my_file_handle = open(file=r"D:\some\wrong\file.txt", mode="w")
    my_logger.info("File opened")
except Exception as e:
    my_logger.info("Reached Exception except block")
    my_logger.error(f"Not able to open file: Because of : {e}")
    my_logger.warning("In this block, you are not ending the program using exit(). program may continue to execute till end")
else:
    my_logger.info("Reached else-block")
    my_file_handle.write("Hi")
    my_file_handle.write("Hello")
finally:
    my_logger.info("Reached finally-block")
    try:
        my_file_handle.close()
        my_logger.info("File closed")
    except Exception as e:
        my_logger.info("Reached Exception except block")
        my_logger.error(f"Not able to close file: Because of : {e}")
        my_logger.debug("May be you can check path provided in open() function")

my_logger.info("Program End")

print("Capturing log of above sample code in my_logfile.log, Please check 'my_logfile.log'.")

print("#"*40, end="\n\n")
#############################