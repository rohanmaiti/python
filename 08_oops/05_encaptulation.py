""" What is encapsulation? """
# Encapsulation groups data with the methods that operate on it.
# Access modifiers: Keywords like private, protected, and public control which parts of a class external code can see or touch.


""" Public attributes and methods """
# class Car:
#     def __init__(self, brand, model):
#         self.brand = brand
#         self.model = model

#     def print_car(self):
#         print(f"Brand: {self.brand}, model: {self.model}")


# car = Car("Toyota", "Fortuner")
# print(car.brand)
# car.print_car()


"""
Protected attributes and methods
# A single underscore means internal use by convention, not enforced access.
# in inheritance it get passed to the child class unlike private method/attr
"""
# class User:
#     def __init__(self, name, role):
#         self.name = name
#         self._role = role

#     def _format_role(self):
#         return self._role.upper()

# user1 = User("Rohan", "admin")
# print(user1._role);
# user1._format_role();

"""
Private attributes and methods -- enforced access
# Double underscores trigger name mangling, not security or secrecy.
"""
# class Employee:
#     def __init__(self, salary):
#         self.__salary = salary

#     def __calculate_bonus(self):
#         return self.__salary * 0.10

#     def total_pay(self):
#         return self.__salary + self.__calculate_bonus()


# employee = Employee(50000)
# print(employee.total_pay())  # 55000.0
# print(employee.__salary)      # AttributeError
# employee.__calculate_bonus()  # AttributeError


"""
Name mangling:
Python rewrites __salary inside Employee to _Employee__salary.
"""
# print(vars(employee))  # {'_Employee__salary': 50000} # vars only prints the instace attrs only
# employee._Employee__salary works, but callers should use the public API.
# print(employee._Employee__salary)


""" Traditional getter and setter """
# class Student:
#     def __init__(self, age):
#         self.set_age(age)

#     def get_age(self):
#         return self.__age

#     def set_age(self, age):
#         if type(age) is not int:
#             raise TypeError("Age must be an integer")
#         if age < 0:
#             raise ValueError("Age cannot be negative")
#         self.__age = age


# student = Student(20)
# student.set_age(21)
# print(student.get_age())  # 21
# student.set_age(-1)  # ValueError


""" @property (getter) """
# class Person:
#     def __init__(self, name):
#         self.name = name  # Use the setter so initial values are validated too.

#     @property
#     def name(self):
#         return self.__name

#     # 8. @name.setter (setter with validation)
#     @name.setter
#     def name(self, value):
#         if not isinstance(value, str):
#             raise TypeError("Name must be a string")
#         if not value.strip():
#             raise ValueError("Name cannot be empty")
#         self.__name = value.strip()

#     # 9. @name.deleter (deleter)
#     @name.deleter
#     def name(self):
#         del self.__name


# person = Person("Rohan")
# print(person.name)  # Getter: no parentheses needed
# person.name = "  Maiti  "
# print(person.name)  # Maiti
# Person(123)       # TypeError
# person.name = ""  # ValueError
# del person.name
# print(person.name)  # AttributeError until a new name is assigned


"""
Read-only properties
# Without a setter, callers can read model but cannot assign to it.
"""
# class Vehicle:
#     def __init__(self, model):
#         self.__model = model

#     @property
#     def model(self):
#         return self.__model


# vehicle = Vehicle("Fortuner")
# print(vehicle.model)
# vehicle.model = "Innova"  # AttributeError


""" Encapsulation with inheritance """
# class Admin(User):
#     def show_role(self):
#         print(f"{self.name}: {self._format_role()}")


# class Manager(Employee):
#     def show_pay(self):
#         # self.__salary here would look for _Manager__salary, not _Employee__salary.
#         print(f"Total pay: {self.total_pay()}")


# admin = Admin("Rohan", "admin")
# admin.show_role()  # Rohan: ADMIN
# manager = Manager(60000)
# manager.show_pay()  # Total pay: 66000.0
# print(vars(manager))  # {'_Employee__salary': 60000}


"""
Real-world example: bank account
# Use whole currency units. Only deposits and withdrawals can change the
# balance through the public interface.
"""
# class BankAccount:
#     def __init__(self, owner, balance=0):
#         if type(balance) is not int:
#             raise TypeError("Balance must be an integer")
#         if balance < 0:
#             raise ValueError("Initial balance cannot be negative")
#         self.owner = owner
#         self.__balance = balance

#     @property
#     def balance(self):
#         return self.__balance

#     def _validate_amount(self, amount):
#         if type(amount) is not int:
#             raise TypeError("Amount must be an integer")
#         if amount <= 0:
#             raise ValueError("Amount must be positive")

#     def deposit(self, amount):
#         self._validate_amount(amount)
#         self.__balance += amount

#     def withdraw(self, amount):
#         self._validate_amount(amount)
#         if amount > self.__balance:
#             raise ValueError("Insufficient balance")
#         self.__balance -= amount


# account = BankAccount("Rohan", 1000)
# account.deposit(500)
# account.withdraw(200)
# print(account.balance)  # 1300
# account.balance = 100000  # AttributeError
# account.withdraw(5000)    # ValueError
# account.deposit(-500)     # ValueError
