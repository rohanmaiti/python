# ==================================================
# PYTHON VARIABLE SCOPE (LEGB RULE)
# ==================================================

# L - Local     : Inside the current function
# E - Enclosing : Inside the enclosing function
# G - Global    : At the module/file level
# B - Built-in  : Predefined names like print, len, max


# ==================================================
# 1. LOCAL SCOPE
# ==================================================

# Variables declared inside a function are local to
# that function and cannot be accessed outside it.

def fun():
    x = 10
    print(x)  # 10

fun()

# print(x)  # NameError


# ==================================================
# 2. GLOBAL SCOPE
# ==================================================

# Variables declared outside any function are global
# variables and can be accessed inside functions.

x = 10

def fun():
    print(x)  # 10

fun()
print(x)  # 10


# --------------------------------------------------
# Reading vs modifying a global variable
# --------------------------------------------------

# Reading a global variable does not require
# the global keyword.

counter = 0

def fun():
    print(counter)

fun()


# Reassigning a global variable inside a function
# requires the global keyword.

counter = 0

def fun():
    global counter

    for i in range(5):
        counter += 1

fun()
print(counter)  # 5


# Without the global keyword, Python treats counter
# as a local variable because we are assigning to it.

counter = 0

def fun():
    counter += 1  # UnboundLocalError

# fun()


# ==================================================
# 3. ENCLOSING SCOPE (nonlocal)
# ==================================================

# Used in nested functions.
# The nonlocal keyword allows an inner function to
# reassign a variable of an enclosing function.

def outer():
    counter = 0

    def inner():
        nonlocal counter
        counter += 1

    inner()
    print(counter)  # 1

outer()

# global   -> Reassign a module-level variable.
# nonlocal -> Reassign an enclosing function variable.


# ==================================================
# 4. BUILT-IN SCOPE
# ==================================================

# Predefined names provided by Python.

print(max(10, 20))  # 20
print(min(10, 20))  # 10
print(len("Hello"))  # 5


# ==================================================
# 5. NO ORDINARY BLOCK SCOPE
# ==================================================

# Unlike Java and C++, Python's if, for and while
# blocks do not create separate variable scopes.


# Example: if block

if True:
    username = "Rohan"

print(username)  # Rohan


# Example: for loop

counter = 0

for i in range(5):
    counter += 1

print(counter)  # 5
print(i)        # 4

# No global keyword is required because the loop
# does not create a separate scope.


# Example: while loop

counter = 0

while counter < 5:
    counter += 1

print(counter)  # 5


# ==================================================
# 6. MODIFYING VS REASSIGNING MUTABLE OBJECTS
# ==================================================

# Modifying the contents of a global mutable object
# does not require the global keyword.

arr = []

def fun():
    arr.append(10)

fun()
print(arr)  # [10]


# Similarly, for a dictionary:

user = {"name": "Rohan"}

def fun():
    user["name"] = "Rahul"

fun()
print(user)  # {'name': 'Rahul'}


# However, reassigning the variable to a different
# object requires the global keyword.

arr = []

def fun():
    global arr
    arr = [10, 20]

fun()
print(arr)  # [10, 20]


# ==================================================
# 7. VARIABLE SHADOWING
# ==================================================

# A local variable can have the same name as a
# global variable. They are separate bindings.

x = 10

def fun():
    x = 20
    print(x)  # 20

fun()
print(x)  # 10


# ==================================================
# QUICK REVISION
# ==================================================

# Reading a global variable       -> No keyword
# Reassigning a global variable   -> global
# Reading an enclosing variable   -> No keyword
# Reassigning enclosing variable  -> nonlocal
# Modifying a global list/dict    -> No keyword
# Declaring a local variable      -> No keyword
# if, for, while                  -> No separate scope

# IMPORTANT:
# 1. Python does not implicitly wrap the program
#    inside a function.
#
# 2. Variables at the top level are global variables.
#
# 3. Scope belongs to the variable name (binding),
#    not the object it references.
#
# 4. Python searches for names in LEGB order:
#    Local -> Enclosing -> Global -> Built-in.
