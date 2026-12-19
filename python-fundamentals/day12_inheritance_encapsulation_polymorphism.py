# Day 12: inheritance, encapsulation, polymorphism, abstraction (Dec 18-19, 2026)
from abc import ABC, abstractmethod

class Vehicle:
    def __init__(self, brand):
        self.brand = brand
    def info(self):
        print("This is a", self.brand)      # print, not return

class Car(Vehicle):                          # inheritance
    def honk(self):
        print(self.brand, "goes Beep!")

class Bike(Vehicle):
    def info(self):                          # overriding
        print("This is a bike:", self.brand)

class Wallet:                                # encapsulation: private __money, use methods
    def __init__(self, money=0):
        self.__money = money
    def add(self, amount):
        if amount > 0:
            self.__money += amount
    def get_money(self):
        return self.__money

class Bird:                                  # polymorphism: same method name, different classes
    def move(self):
        print("Flies")
class Fish:
    def move(self):
        print("Swims")

class Employee(ABC):                         # abstraction with abc
    def __init__(self, name):
        self.name = name
    @abstractmethod
    def salary(self):
        pass
class Manager(Employee):
    def salary(self):
        return 90000
class Clerk(Employee):
    def salary(self):
        return 30000

class Vehicles(ABC):
    @abstractmethod
    def wheels(self):
        pass
