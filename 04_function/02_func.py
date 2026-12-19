"""
The pass Statement
function definitions cannot be empty, but if you for some reason
have a function definition with no content, put in the pass statement
to avoid getting an error.
"""

def myfunction():
  pass


# Function return None if not return statement is there
def goodDay():
  print('Good day function')

val = goodDay()
print(val)

#* if function is not returning anything then it will return None | similar to js (undefined)


""" Important rule """
# - Positional arguments must come before keyword arguments.
# - Keyword arguments can be passed in any order.
# - *args collects extra positional arguments into a tuple.
# - **kwargs collects extra keyword arguments into a dictionary.

def func(a, name, b=20, *args, c=30, e, **kwargs):
    print(a, name, b, args, c, e, kwargs)

func(10, "Rohan", 20, 40, 50, c=60, d=70, e=10)
