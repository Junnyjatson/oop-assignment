#!/usr/bin/env python3
"""oop_assignment.py
Beginner-friendly demonstration of OOP: classes, inheritance, encapsulation, polymorphism.
"""

from typing import List
import uuid

# ========== Assignment 1: Design Your Own Class ==========
class Device:
    """A generic device with a brand, model, and a private serial number."""
    def __init__(self, brand: str, model: str):
        self.brand = brand
        self.model = model
        # private attribute (name mangling)
        self.__serial = uuid.uuid4().hex[:8]

    @property
    def serial(self):
        """Read-only access to the serial number (demonstrates encapsulation)."""
        return self.__serial

    def __str__(self):
        return f"{self.brand} {self.model} (SN: {self.serial})"

class Smartphone(Device):
    """A simple Smartphone class with apps and battery management."""
    def __init__(self, brand: str, model: str, battery_percent: float = 100.0):
        super().__init__(brand, model)
        self.battery = float(battery_percent)
        self.apps: List[str] = []

    def make_call(self, number: str):
        if self.battery <= 0:
            return "Cannot make call: battery is dead."
        # simulate battery use
        self.battery -= 1.5
        return f"Calling {number}... (battery: {self.battery:.1f}%)"

    def install_app(self, app_name: str):
        if app_name in self.apps:
            return f"{app_name} is already installed."
        self.apps.append(app_name)
        # installing uses a bit of battery
        self.battery -= 0.5
        return f"Installed {app_name}. Battery now {self.battery:.1f}%"

    def charge(self, amount: float):
        if amount <= 0:
            return "Charge amount must be positive."
        self.battery = min(100.0, self.battery + amount)
        return f"Charged to {self.battery:.1f}%"

    def info(self):
        return {
            'brand': self.brand,
            'model': self.model,
            'serial': self.serial,
            'battery': round(self.battery, 1),
            'apps': list(self.apps)
        }

class GamingPhone(Smartphone):
    """A specialized Smartphone that overrides install_app to show specialization."""
    def __init__(self, brand: str, model: str, battery_percent: float = 100.0, gpu_boost: bool = False):
        super().__init__(brand, model, battery_percent)
        self.gpu_boost = gpu_boost

    def install_app(self, app_name: str):
        # override: gaming phone warns about performance mode
        base_msg = super().install_app(app_name)
        if self.gpu_boost:
            return base_msg + " (Installed with GPU Boost ON)"
        return base_msg + " (GamingPhone)"

# ========== Activity 2: Polymorphism Challenge ==========
class Vehicle:
    """Base vehicle class. Defines move() as the common action to be implemented by subclasses."""
    def __init__(self, name: str):
        self.name = name

    def move(self) -> str:
        raise NotImplementedError("Subclasses should implement move().")

class Car(Vehicle):
    def move(self) -> str:
        return f"{self.name}: Driving on the road 🚗"

class Plane(Vehicle):
    def move(self) -> str:
        return f"{self.name}: Flying in the sky ✈️"

class Boat(Vehicle):
    def move(self) -> str:
        return f"{self.name}: Sailing on the water ⛵"

class Animal:
    """Base animal class demonstrating polymorphism with move()."""
    def __init__(self, name: str):
        self.name = name

    def move(self) -> str:
        raise NotImplementedError("Subclasses should implement move().")

class Dog(Animal):
    def move(self) -> str:
        return f"{self.name}: Running on land 🐕"

class Bird(Animal):
    def move(self) -> str:
        return f"{self.name}: Flying with wings 🐦"

class Fish(Animal):
    def move(self) -> str:
        return f"{self.name}: Swimming in water 🐟"

# Utility function to demonstrate polymorphism: it accepts any objects that implement move()
def perform_moves(things: List[object]):
    print('\n--- Polymorphism Demo: calling move() on many objects ---')
    for t in things:
        # we check for callable move just to be safe, demonstrating duck-typing
        move_func = getattr(t, 'move', None)
        if callable(move_func):
            print(move_func())
        else:
            print(f"{t} does not implement move()")


def main():
    print("OOP Assignment Demo — Objects, Inheritance, Encapsulation, Polymorphism\n")

    # Assignment 1: Create and use Smartphone objects
    print("--- Assignment 1: Design Your Own Class ---")
    phone = Smartphone('Nebo', 'N1000', battery_percent=90)
    print('Created phone:', phone)
    print(phone.install_app('ChatApp'))
    print(phone.make_call('+1234567890'))
    print(phone.charge(5))
    print('Phone info dict:', phone.info())

    gaming = GamingPhone('GameMax', 'UltraX', battery_percent=80, gpu_boost=True)
    print('\nCreated gaming phone:', gaming)
    print(gaming.install_app('MegaGame'))
    print('Gaming phone info:', gaming.info())

    # Encapsulation demo: serial is accessible via property, but __serial is private
    print('\nEncapsulation demonstration: serial (read-only):', phone.serial)
    # Trying to access phone.__serial would fail (it's name-mangled)

    # Activity 2: Polymorphism with Vehicles and Animals
    car = Car('FamilyCar')
    plane = Plane('CargoPlane')
    boat = Boat('Sailor')
    dog = Dog('Rex')
    bird = Bird('Tweety')
    fish = Fish('Goldie')

    # Mixed list (vehicles and animals) — they all define move(), so we can call move() on them
    movers = [car, plane, boat, dog, bird, fish]
    perform_moves(movers)

    # Demonstrate polymorphism further: store moveables in a list and loop
    print('\n--- Another polymorphism example: using a function that expects move() ---')
    for obj in movers:
        print(f"{obj.__class__.__name__} -> {obj.move()}")

    # Show overriding: GamingPhone.install_app had a different behavior than Smartphone.install_app
    print('\n--- Method overriding/demo of specialization ---')
    basic_phone = Smartphone('Simple', 'S1')
    advanced_phone = GamingPhone('ProG', 'G7', gpu_boost=False)
    print(basic_phone.install_app('ChatApp'))
    print(advanced_phone.install_app('ChatApp'))

if __name__ == '__main__':
    main()
