# Day 11 notes - OOP: classes, objects, constructors, methods
- class = blueprint; object = one thing built from it (Cat(), Dog("Bruno", 3)). One class, many objects, each with its OWN data.
- __init__(self, ...) is the constructor: runs automatically when the object is created. Two underscores on BOTH sides.
- self = the object itself that called the method; Python passes it automatically (a.deposit(50) -> self is a).
- self.name = name stores the value INSIDE the object (attribute). Without self. it is only a local variable.
- Method = function inside a class. Methods share data through self.attribute.
- __str__ must RETURN a string; print(obj) uses it.
- A method and an attribute must not share a name (balance vs balance()): 'int' object is not callable.
- Every path of a method should return (is_long returned None for short books).
## Mistakes
- _init_ with one underscore: TypeError: Dog() takes no arguments.
- method named balance() hid the attribute balance.
- __str__ returned width*height (20) instead of "4 x 5".
- is_long had no return for False -> None.
## LeetCode
- 1603 Design Parking System: class with __init__ and a method; O(1).
- 1475 Final Prices: nested loops O(n^2); monotonic stack O(n) later.
