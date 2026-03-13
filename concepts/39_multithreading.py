"""
multithreading:
    https://docs.python.org/3/library/threading.html

IMPORTANT: in python, multithreading is not parallel but multithreading is supported

multiprocessing: we need to use this if we want complete parallel execution
https://docs.python.org/3/library/multiprocessing.html
"""

"""
When we run any program, it will create one process for
that program and that process will get executed. This process
we can see in task-manager
"""

"""
To speedup the execution,
We can split one-program/one-process in smaller-program
and run parallelly. This smaller-program/block are called THREADS
"""

"""
if multithreading in python is not parallel
then what is the use of multithreading in python?

In multithreading, while interpreter executing one-thread, if that thread is
waiting for some resource then during that time interpreter will
take another thread for execution. So we are making use of waiting time
of thread
"""

print("WITHOUT using multithreading")
print("-"*20)
# ----------------

import time

start_time = time.time()

def my_square_function(my_list):
    for x in my_list:
        print("Square: ", x*x)

def my_cube_function(my_list):
    for x in my_list:
        print("Cube: ", x*x*x)


L = [10, 20, 30, 40, 50]
my_square_function(L)
my_cube_function(L)

end_time = time.time()
print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
#############################

print("USING multithreading")
print("-"*20)
# ----------------

import time

start_time = time.time()

def my_square_function(my_list):
    for x in my_list:
        print("Square: ", x*x)

def my_cube_function(my_list):
    for x in my_list:
        print("Cube: ", x*x*x)


L = [10, 20, 30, 40, 50]
from threading import Thread

thread_1 = Thread(target=my_square_function, args=(L,))
thread_2 = Thread(target=my_cube_function, args=(L,))

thread_1.start() # start the thread execution but don't wait here till it completes its execution
# start() will just start the thread and goto next line
thread_2.start()

thread_1.join() # wait here till thread_1 completes its execution
thread_2.join() # wait here till thread_2 completes its execution

end_time = time.time()
print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
#############################

print("WITH DELAY: WITHOUT using multithreading")
print("-"*20)
# ----------------

import time

start_time = time.time()

def my_square_function(my_list):
    for x in my_list:
        print("Square: ", x*x)
        time.sleep(0.1)

def my_cube_function(my_list):
    for x in my_list:
        print("Cube: ", x*x*x)
        time.sleep(0.1)


L = [10, 20, 30, 40, 50]
my_square_function(L)
my_cube_function(L)

end_time = time.time()
print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
#############################

print("WITH DELAY: USING multithreading")
print("-"*20)
# ----------------

import time

start_time = time.time()

def my_square_function(my_list):
    for x in my_list:
        print("Square: ", x*x)
        time.sleep(0.1)

def my_cube_function(my_list):
    for x in my_list:
        print("Cube: ", x*x*x)
        time.sleep(0.1)


L = [10, 20, 30, 40, 50]
from threading import Thread

thread_1 = Thread(target=my_square_function, args=(L,))
thread_2 = Thread(target=my_cube_function, args=(L,))

thread_1.start() # start the thread execution but don't wait here till it completes its execution
# start() will just start the thread and goto next line
thread_2.start()

thread_1.join() # wait here till thread_1 completes its execution
thread_2.join() # wait here till thread_2 completes its execution

end_time = time.time()
print("Time Taken: ", end_time - start_time)

print("#"*40, end="\n\n")
#############################