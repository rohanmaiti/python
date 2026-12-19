# **************** POLYMORPHISM IN PYTHON ****************

# Since we already know OOP from C++ and Java,
# let's focus on how Python handles polymorphism differently.

# Python supports:
# 1. Method overriding (Runtime polymorphism)
# 2. Duck typing
# 3. Operator overloading (Magic / Dunder methods)
# 4. Built-in polymorphic functions

# Python does NOT support traditional method overloading
# based on parameter signatures like C++ and Java.


# **************** 1. METHOD OVERRIDING ****************

class Car:
    total_car = 0  # Class variable, similar to static in Java/C++
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
        Car.total_car += 1

    def fuel_type(self):
        return "Petrol or Diesel"

    def get_brand(self):
        return self.brand

    def print_car(self):
        print(f"Car brand is {self.brand} and model is {self.model}")


class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand, model)
        self.battery_size = battery_size

    def fuel_type(self):
        return "Electric power"


my_petrol_car = Car("Hyundai", "i20")
my_electric_car = ElectricCar("Tesla", "Model 3", "75 kWh")

print(my_petrol_car.fuel_type())    # Petrol or Diesel
print(my_electric_car.fuel_type())  # Electric power

# This is RUNTIME polymorphism.
# Python decides which method to call based on the actual object.

# C++  -> Requires virtual for runtime dispatch through base references.
# Java -> Ordinary instance methods are virtual by default.
# Python -> Ordinary instance methods use dynamic dispatch.
# No virtual keyword is required.


# * Actual use case of runtime polymorphism

cars = [my_petrol_car, my_electric_car]

for car in cars:
    print(car.fuel_type())

# Same method call, different implementations.
# No need to check the object's type manually.


# **************** 2. DUCK TYPING ****************

# This is one of the most important concepts in Python.

# "If it walks like a duck and quacks like a duck,
#  then it can be treated like a duck."

# Unlike typical Java interface-based polymorphism,
# a common user-defined parent class is not required.


class Cat:
    def speak(self):
        return "Meow"


class Dog:
    def speak(self):
        return "Bark"


class Robot:
    def speak(self):
        return "Hello human"


def animal_sound(animal):
    print(animal.speak())


animal_sound(Dog())    # Bark
animal_sound(Cat())    # Meow
animal_sound(Robot())  # Hello human

# Robot is not an animal.
# None of these classes explicitly implement a common interface.
# Python only cares whether the required operation is supported.

# animal_sound(10)
# AttributeError: 'int' object has no attribute 'speak'

# Missing methods are generally discovered at runtime
# when the operation is attempted.


# **************** 3. METHOD OVERLOADING ****************

# In C++ and Java, we can define multiple methods
# with the same name but different parameter signatures.

# Python does NOT support this traditional form of overloading.


class Calculator:
    def add(self, a, b):
        return a + b

    def add(self, a, b, c):
        return a + b + c


calc = Calculator()

print(calc.add(10, 20, 30))  # 60

# print(calc.add(10, 20))
# TypeError: Missing required argument 'c'

# WHY?
# A class body creates a namespace.
# The second definition binds the name 'add' to a new function,
# replacing the previous definition.

# This is NOT method overriding.
# Both methods are defined inside the SAME class.


# * Alternative 1: Default arguments

class DefaultCalculator:
    def add(self, a, b, c=0):
        return a + b + c


calc = DefaultCalculator()

print(calc.add(10, 20))      # 30
print(calc.add(10, 20, 30))  # 60


# * Alternative 2: Variable-length arguments (*args)

class FlexibleCalculator:
    def add(self, *args):
        return sum(args)


calc = FlexibleCalculator()

print(calc.add(10, 20))              # 30
print(calc.add(10, 20, 30))          # 60
print(calc.add(10, 20, 30, 40, 50))  # 150

# These alternatives provide similar flexibility,
# but they are NOT compile-time method overloading.


# **************** 4. OPERATOR OVERLOADING ****************

# Similar to C++ operator overloading.
# Java does not allow user-defined operator overloading.

# Python implements it using special methods,
# also called Magic Methods or Dunder Methods.

print(10 + 20)              # 30
print("Hello " + "World")   # Hello World
print([1, 2] + [3, 4])      # [1, 2, 3, 4]

# Same operator (+), different behavior depending on operands.


class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return self.x == other.x and self.y == other.y

    def __str__(self):
        return f"Vector({self.x}, {self.y})"


v1 = Vector(10, 20)
v2 = Vector(30, 40)

v3 = v1 + v2

print(v3)                       # Vector(40, 60)
print(v1 == v2)                 # False
print(v1 == Vector(10, 20))     # True

# v1 + v2  -> Uses __add__()
# v1 == v2 -> Uses __eq__()
# print(v1) -> Uses __str__()

# NotImplemented tells Python that this operation is unsupported
# for the given operand, allowing alternative dispatch if available.

# NotImplemented and NotImplementedError are DIFFERENT.


# **************** 5. BUILT-IN POLYMORPHISM ****************

print(len("Python"))                # 6
print(len([10, 20, 30]))            # 3
print(len({"a": 10, "b": 20}))      # 2

# Same function, different object types.
# len() uses the object's __len__ special method.


class Garage:
    def __init__(self):
        self.cars = []

    def add_car(self, car):
        self.cars.append(car)

    def __len__(self):
        return len(self.cars)


garage = Garage()

garage.add_car(my_petrol_car)
garage.add_car(my_electric_car)

print(len(garage))  # 2

# Our own class now works with Python's built-in len().
# This is an example of implementing a Python protocol.


# **************** 6. super() AND OVERRIDING ****************

# We can EXTEND parent behavior instead of replacing it entirely.


class HybridCar(Car):
    def fuel_type(self):
        return super().fuel_type() + " + Electric power"


hybrid_car = HybridCar("Toyota", "Prius")

print(hybrid_car.fuel_type())
# Petrol or Diesel + Electric power

# super() follows the Method Resolution Order (MRO).
# It does not necessarily mean the direct parent class
# when multiple inheritance is involved.


# **************** 7. isinstance() VS type() ****************

print(isinstance(my_electric_car, ElectricCar))  # True
print(isinstance(my_electric_car, Car))          # True

print(type(my_electric_car) is ElectricCar)     # True
print(type(my_electric_car) is Car)             # False

# isinstance() considers inheritance.
# type(obj) is SomeClass -> checks the exact type.

# Similar concept to instanceof in Java.
# Prefer isinstance() when inheritance should be considered.

# However, avoid unnecessary type checking
# when duck typing can solve the problem.


# **************** 8. CLASS VARIABLE ****************

print(Car.total_car)  # 3

# Shared counter for Car and its subclasses because
# the constructor explicitly increments Car.total_car.


# **************** 10. WHICH METHOD DOES EACH OPERATOR USE? ****************

# We used __add__ for + in Vector. The same idea works for * and /.
# Here's a quick lookup table for arithmetic operators:

# a + b         __add__        Addition
# a - b         __sub__        Subtraction
# a * b         __mul__        Multiplication
# a / b         __truediv__    True division:  7 / 2  gives 3.5
# a // b        __floordiv__   Floor division: 7 // 2 gives 3
# a % b         __mod__        Remainder:      7 % 2  gives 1
# a ** b        __pow__        Power:          7 ** 2 gives 49
# a @ b         __matmul__     Matrix multiplication
# divmod(a, b)  __divmod__     Both results: divmod(7, 2) gives (3, 1)

# Comparisons:
# ==  __eq__      !=  __ne__
# <   __lt__      >   __gt__
# <=  __le__      >=  __ge__

# Bitwise operators:
# &   __and__     |   __or__      ^   __xor__
# <<  __lshift__  >>  __rshift__  ~   __invert__

# Unary operators (only one operand):
# -a  __neg__     +a  __pos__     abs(a)  __abs__

# Careful: ** means power, but ^ means bitwise XOR, just like in C++.
# __and__ is for &, not for the keyword 'and'. You can't directly overload
# 'and', 'or', 'not' or 'is'. You can use __bool__ to decide whether
# an object counts as true or false in a condition.


# **************** 11. WHY ARE THERE THREE METHODS FOR *? ****************

# Think about where our object appears: a * 5, 5 * a, or a *= 5.
# Let's make a small class that works with an int on the other side.


class Number:
    def __init__(self, value):
        self.value = value

    def __mul__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        return Number(self.value * other)

    def __rmul__(self, other):
        # Multiplication gives the same result in either order here.
        return self * other

    def __imul__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        self.value *= other
        return self

    def __truediv__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        return Number(self.value / other)

    def __pow__(self, other):
        if not isinstance(other, int):
            return NotImplemented
        return Number(self.value ** other)

    def __str__(self):
        return str(self.value)


a = Number(10)
print(a * 5)   # 50  -> Number.__mul__
print(5 * a)   # 50  -> int can't handle Number, so Python tries __rmul__
print(a / 4)   # 2.5 -> Number.__truediv__
print(a ** 2)  # 100 -> Number.__pow__

# Why return Number(...) instead of a plain int or float?
# So the result is still a Number and we can keep using our methods.
print((a * 3) ** 2)  # 900
print(a)             # 10 (the original object hasn't changed)

same_object = a
a *= 5              # __imul__ changes this object and returns it.
print(same_object)  # 50 (both names still refer to the same object)

# If __imul__ is missing or returns NotImplemented, Python falls back
# to a = a * 5. Then a would point to a new Number, and same_object
# would still point to the original Number(10).

# The same naming pattern works for other operators:
# Normal       Reflected       In-place
# __add__      __radd__        __iadd__      (+)
# __sub__      __rsub__        __isub__      (-)
# __mul__      __rmul__        __imul__      (*)
# __truediv__  __rtruediv__    __itruediv__  (/)
# __pow__      __rpow__        __ipow__      (**)

# Order matters for subtraction and division: 10 / a isn't a / 10.
# Also, if the right operand is a subclass of the left operand's type,
# Python can try its own reflected method first.


# **************** 12. WHAT'S THE PARENT CLASS OF ALL CLASSES? ****************

# Java calls it Object. Python calls it object (lowercase).
# In Python 3, writing class Car: is the same as class Car(object):

print(Car.__base__ is object)       # True
print(ElectricCar.__base__ is Car)  # True
print(object.__base__)              # None: object has no parent.

# Even numbers, functions and classes are objects in Python.
print(isinstance(10, object))     # True
print(isinstance(None, object))   # True
print(isinstance(add, object))    # True
print(isinstance(Car, object))    # True

# A surprising example: bool is a subclass of int.
print(issubclass(bool, int))  # True
print(True + True)            # 2 (True acts like 1, False like 0)


# **************** 13. WHAT DO WE GET FROM object? ****************

# Even an empty class can be printed and compared. Why?
# It inherits default methods from object.


class Empty:
    pass


first = Empty()
second = Empty()
print(first == second)  # False: by default, separate instances aren't equal.
print(first is second)  # False: 'is' always checks identity.

# Compare this with Vector above: two different vectors can be equal
# because we wrote __eq__ to compare their coordinates.

# Java equivalent   Python              What it does
# toString()        __str__             Text for users, e.g. print(obj)
# equals()          __eq__              Compares values with ==
# hashCode()        __hash__            Supplies a hash for sets and dict keys
# getClass()        type(obj)           Gives the object's class

# A few more useful methods:
# __repr__          Text for debugging, e.g. repr(obj)
# __new__           Creates the instance
# __init__          Initializes it after creation
# __getattribute__  Reads an attribute, e.g. car.brand
# __setattr__       Sets an attribute, e.g. car.brand = "Honda"
# __delattr__       Deletes an attribute, e.g. del car.brand

# Try print(dir(object)) to see the full list.


# **************** 14. HOW DO I CHECK THE INHERITANCE CHAIN? ****************

# __class__  -> Which class created this instance?
# __base__   -> What's the main direct parent?
# __bases__  -> What are all the direct parents? Python allows several.
# __mro__    -> In what order does Python look through the classes?

print(my_electric_car.__class__.__name__)  # ElectricCar
print(ElectricCar.__base__.__name__)       # Car
print([cls.__name__ for cls in ElectricCar.__bases__])  # ['Car']
print([cls.__name__ for cls in ElectricCar.__mro__])    # ['ElectricCar', 'Car', 'object']

# ElectricCar defines fuel_type(), so Python finds it there.
# It doesn't define get_brand(), so Python looks next in Car.
print(my_electric_car.get_brand())  # Tesla
