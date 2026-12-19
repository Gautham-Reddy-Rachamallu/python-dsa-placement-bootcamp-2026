# Day 12 notes - inheritance, encapsulation, polymorphism, abstraction
- Inheritance: class Dog(Animal): child gets all of the parent's attributes and methods. Python looks in the child first, then the parent.
- Overriding: a child method with the same name replaces the parent's. A child with NO such method uses the parent's.
- Encapsulation: keep data protected, change it only through methods that check the rules (if amount > 0).
  _x = convention (still changeable). __x = name-mangled to _Class__x; outside a.__x is a different, new attribute (AttributeError if only read). Not truly locked.
- Polymorphism: same method name, different behaviour per class; a loop calls obj.move() on any of them.
- Abstraction: show WHAT, hide HOW. Simple way: raise NotImplementedError (fires only when called).
  Strict way: from abc import ABC, abstractmethod. Creating an object of a class that misses an abstract method gives TypeError at creation.
- `raise` must be on one line with the error: raise NotImplementedError("...").
## Mistakes
- Vehicle.info returned the brand instead of printing; match the exact output asked.
- bare `raise` on its own line gives RuntimeError: No active exception to reraise.
- said __x cannot be read or changed (too strong).
## LeetCode
- 1816 Truncate Sentence: split + slice, join. 832 Flipping an Image: reverse row [::-1] and invert, O(n^2).
