# Day 11: OOP - classes, objects, __init__, self, methods (Dec 17-18, 2026)
class Dog:
    def __init__(self, name, age):      # double underscores on both sides
        self.name = name
        self.age = age
    def bark(self):
        print(f"{self.name} says Woof!")

class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def show(self):
        print(f"{self.name} has {self.marks} marks")

class Account:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if amount > self.balance:
            print("Not enough money")
        else:
            self.balance -= amount
    def get_balance(self):              # method name differs from the attribute 'balance'
        return self.balance

class Counter:
    def __init__(self):
        self.count = 0
    def add(self):
        self.count += 1
    def reset(self):
        self.count = 0
    def get(self):
        return self.count

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    def __str__(self):
        return f"{self.width} x {self.height}"

class Book:
    def __init__(self, title, pages):
        self.title = title
        self.pages = pages
    def is_long(self):
        return self.pages > 300
    def __str__(self):
        return self.title
