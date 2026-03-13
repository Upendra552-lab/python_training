"""
In 17th program, we tried
1. how to use only positional arguments in a function
2. how to use only keyword arguments in a function

in 18th program, we tried
3. How to use only variable positional arguments  in a function
4. How to use only variable keyword arguments in function

In this program, we are trying to use all type of arguments in one funtion
- We can combine one or more type of arguments in single function BUT
we need to follow below order
"""

"""
If we want to combine one or more type of arguments in single function
THEN
we need to follow below order

1st put all positional arguments IF ANY
then
put variable positional arguments IF ANY
then
put keyword arguments IF ANY
then
put variable keyword arguments IF ANY
"""
print("All in one function")
print("-"*20)
# ----------------

def my_function(a, b, *c, d, e, **f):
    print("positional argument 'a': ", a)
    print("positional argument 'b': ", b)
    print("variable positional arguments 'c':", c)
    print("keyword argument 'd':", d)
    print("keyword argument 'e':", e)
    print("variable keyword argument 'f':", f, end="\n\n")


my_function(10, 20, 30, 40, 50, d=60, e=70, x=80, y=90, z=100)

print("#"*40, end="\n\n")
#############################

