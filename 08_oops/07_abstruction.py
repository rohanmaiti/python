"""Abstraction means showing WHAT something does and hiding HOW it works.
You call car.start() without knowing how the engine starts.
"""

from abc import ABC, abstractmethod
from typing import Protocol


"""
What makes a class abstract?
# Inheriting from ABC alone doesn't prevent you from creating an object.
# A class is abstract if it has at least one method still marked as abstract,
# whether it defines that method itself or inherits it.
# """
class Vehicle(ABC):
    # @abstractmethod makes start() abstract. have to use pass if no body
    @abstractmethod
    def start(self) -> None:
        pass

    # Unlike in Java, an abstract method can have a body.
    # A subclass must still override stop(), but it can reuse this code.
    @abstractmethod
    def stop(self) -> None:
        print("Applying the brakes...")

    # A concrete method is ready to use. Overriding it is optional.
    def fuel_type(self) -> str:
        return "Petrol"


# car =  Vehicle()  # TypeError: start() and stop() are abstract.


""" What if a subclass implements only one method? """
class HondaCar(Vehicle):
    def start(self) -> None:
        print("Honda car starts: vroom vroom!")

    # Without this override, HondaCar() would raise TypeError.
    def stop(self) -> None:
        super().stop()  # Run the braking code from Vehicle.stop() first.
        print("Honda car stops.")


# HondaCar is now concrete: it implements both required methods.
car = HondaCar()
print("Fuel type:", car.fuel_type())  # Uses Vehicle's default: Petrol.
car.start()
car.stop()


"""
How do we require charge() only for vehicles that can recharge?
# Keep charge() in a separate ABC. This acts like an interface:
# it says which method is required without deciding how charging works.
"""
class Chargeable(ABC):
    @abstractmethod
    def charge(self) -> None:
        pass


"""
# Multiple inheritance means inheriting from more than one class.
# Vehicle requires start() and stop(). Chargeable adds charge().
"""
class ElectricScooter(Vehicle, Chargeable):
    def start(self) -> None:
        print("Electric scooter powers on.")

    def stop(self) -> None:
        super().stop()
        print("Electric scooter stops.")

    # The default 'Petrol' doesn't fit, so we replace it.
    def fuel_type(self) -> str:
        return "Electricity"

    def charge(self) -> None:
        print("Electric scooter is charging.")


scooter = ElectricScooter()
print("Fuel type:", scooter.fuel_type())  # Electricity
scooter.charge()


"""
#  How can one function work with both vehicles?
# Abstraction: take_trip() doesn't need to know how either vehicle starts.
"""
def take_trip(vehicle: Vehicle) -> None:
    vehicle.start()
    print("Travelling to the park...")
    vehicle.stop()


# Polymorphism: the same vehicle.start() call runs a different method
# depending on which object we pass in.
take_trip(car)
take_trip(scooter)


"""
# 5. Can a phone use the charger without inheriting from Chargeable ?
# A Protocol tells a type checker which methods an object needs.
# Here, any object with a matching charge() method qualifies.
"""
class SupportsCharging(Protocol):
    def charge(self) -> None: ...


class Phone:
    def charge(self) -> None:
        print("Phone is charging.")


def use_charger(device: SupportsCharging) -> None:
    device.charge()


use_charger(scooter)
use_charger(Phone())

# At runtime, Python simply tries to call charge(). This is duck typing.
# The type hint can warn us before we run the code, but it doesn't enforce the rule.
# use_charger(car)  # AttributeError: HondaCar has no charge() method.
