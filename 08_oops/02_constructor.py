#==================================================
# CONSTRUCTORS IN PYTHON
#==================================================

# A constructor is used to initialize an object
# when an instance of a class is created.
#
# In Python, __init__() is commonly called a constructor.
#
# Technically:
# __new__()  -> Creates the object.
# __init__() -> Initializes the object.
#
# self refers to the current instance of the class.


# ==================================================
# 1. DEFAULT CONSTRUCTOR
# ==================================================

# If we do not define a constructor, Python uses
# the inherited default constructor (usually object).

class Student:
    pass

s1 = Student()


# ==================================================
# 2. NON-PARAMETERIZED CONSTRUCTOR
# ==================================================

# A constructor that does not accept any arguments
# other than self.

class Student:

    def __init__(self):
        self.name = "Rohan"
        self.age = 23

s1 = Student()

print(s1.name)  # Rohan
print(s1.age)   # 23


# ==================================================
# 3. PARAMETERIZED CONSTRUCTOR
# ==================================================

# A constructor that accepts arguments to initialize
# different objects with different values.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

s1 = Student("Rohan", 23)
s2 = Student("Rahul", 25)

print(s1.name)  # Rohan
print(s2.name)  # Rahul


# ==================================================
# 4. CONSTRUCTOR WITH DEFAULT ARGUMENTS
# ==================================================

# Default arguments allow us to create objects
# with or without passing certain arguments.

class Student:

    def __init__(self, name="Unknown", age=0):
        self.name = name
        self.age = age

s1 = Student()
s2 = Student("Rohan")
s3 = Student("Rahul", 25)

print(s1.name, s1.age)  # Unknown 0
print(s2.name, s2.age)  # Rohan 0
print(s3.name, s3.age)  # Rahul 25


# ==================================================
# 5. CONSTRUCTOR OVERLOADING
# ==================================================

# Unlike Java and C++, Python does not support
# traditional constructor overloading.
#
# If we define multiple __init__() methods,
# the last definition overrides the previous ones.

class Student:

    def __init__(self):
        self.name = "Unknown"

    def __init__(self, name):
        self.name = name

# s1 = Student()  # TypeError

s2 = Student("Rohan")


# --------------------------------------------------
# How to achieve constructor overloading in Python?
# --------------------------------------------------

# Method 1: Using default arguments

class Student:

    def __init__(self, name=None, age=None):
        self.name = name
        self.age = age

s1 = Student()
s2 = Student("Rohan")
s3 = Student("Rohan", 23)


# Method 2: Using *args

class Student:

    def __init__(self, *args):

        if len(args) == 0:
            self.name = "Unknown"
            self.age = 0

        elif len(args) == 1:
            self.name = args[0]
            self.age = 0

        elif len(args) == 2:
            self.name = args[0]
            self.age = args[1]

        else:
            raise TypeError("Too many arguments")

s1 = Student()
s2 = Student("Rohan")
s3 = Student("Rohan", 23)


# ==================================================
# 6. ALTERNATIVE CONSTRUCTOR (@classmethod)
# ==================================================

# Class methods can provide alternative ways
# of creating an object.
#
# cls refers to the current class.
# self refers to the current object.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, data):
        name, age = data.split(",")
        return cls(name, int(age))

s1 = Student("Rohan", 23)
s2 = Student.from_string("Rahul,25")

print(s2.name)  # Rahul
print(s2.age)   # 25


# ==================================================
# 7. COPY CONSTRUCTOR
# ==================================================

# Python does not have a built-in copy constructor
# like C++. However, we can implement one ourselves.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_student(cls, student):
        return cls(student.name, student.age)

s1 = Student("Rohan", 23)
s2 = Student.from_student(s1)

print(s1 is s2)  # False

# Both objects have the same values,
# but they are different objects.


# Python also provides the copy module.

import copy

s3 = copy.copy(s1)      # Shallow copy
s4 = copy.deepcopy(s1)  # Deep copy


# ==================================================
# 8. CONSTRUCTOR IN INHERITANCE (super())
# ==================================================

# super().__init__() is used to call the parent
# class's initializer.

class Person:

    def __init__(self, name):
        self.name = name


class Student(Person):

    def __init__(self, name, roll):
        super().__init__(name)
        self.roll = roll

s1 = Student("Rohan", 101)

print(s1.name)  # Rohan
print(s1.roll)  # 101

# If a child class defines its own __init__(),
# the parent's __init__() is not automatically called.


# ==================================================
# 9. __new__() VS __init__()
# ==================================================

# __new__()  -> Creates and returns the object.
# __init__() -> Initializes the created object.
#
# __new__() is executed before __init__().

class Student:

    def __new__(cls, *args, **kwargs):
        print("Object created")
        return super().__new__(cls)

    def __init__(self, name):
        print("Object initialized")
        self.name = name

s1 = Student("Rohan")

# Output:
# Object created
# Object initialized


# ==================================================
# QUICK REVISION
# ==================================================

# Default constructor      -> No explicit __init__()
# Non-parameterized        -> __init__(self)
# Parameterized            -> __init__(self, arguments)
# Default arguments        -> __init__(self, x=0)
# Constructor overloading  -> Not directly supported
# Alternative constructor  -> @classmethod
# Copy constructor         -> Custom method / copy module
# Parent constructor       -> super().__init__()
# Object creation          -> __new__()
# Object initialization    -> __init__()


# ==================================================
# IMPORTANT POINTS
# ==================================================

# 1. __init__() is automatically called during normal
#    object instantiation.
#
# 2. __init__() must return None.
#
# 3. self represents the current object.
#
# 4. cls represents the current class.
#
# 5. Python does not support traditional constructor
#    overloading like Java or C++.
#
# 6. Default arguments, *args and **kwargs can be
#    used to simulate constructor overloading.
#
# 7. Instance variables are generally initialized
#    inside __init__() using self.variable_name.
#
# 8. Default, non-parameterized and parameterized
#    constructors are common conceptual classifications,
#    not separate constructor mechanisms in Python.
