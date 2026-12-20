# Revision drills: Days 8 to 13 (do each from a blank cell, no looking)
Rule: write it, run it, test with 2 inputs including an edge case. Mark [x] when done. Send me the ones you got stuck on.

## Patterns that keep coming back (do these FIRST)
- [ ] P1 build-a-string: reverse_string(s) with a loop and no slicing (new string, put the new letter in front)
- [ ] P2 best-so-far: biggest(*args) without max(); then smallest(*args)
- [ ] P3 flag then decide after the loop: is_prime(n) as a function (False for 0 and 1)
- [ ] P4 count with a dict: letter counts of "mississippi"
- [ ] P5 return vs print: write add(a, b) with return, call it, store the result, print it

## Day 8 functions
- [ ] count_vowels(s)
- [ ] stats(nums) returns (smallest, largest) in that order, unpack it into lo, hi
- [ ] greet(name, greeting="Hi") with a default and a keyword call

## Day 9 lambda / map / filter / *args / **kwargs
- [ ] sorted(["pear","kiwi","fig"], key=...) by last letter
- [ ] squares of the odd numbers of [1..9] with filter and map
- [ ] total(*args) and show(**kwargs)

## Day 10 comprehensions / iterators / generators
- [ ] [w for w in words if len(w) > 3]
- [ ] generator evens(n) with yield; loop over evens(10)
- [ ] iter() and next() on "cat"; what happens on the 4th next?

## Day 11 OOP
- [ ] class Counter with add, reset, get
- [ ] class Rectangle with area, perimeter, __str__ returning "4 x 5"
- [ ] class Account with deposit and withdraw that refuses overdraft

## Day 12 inheritance / encapsulation / abstraction
- [ ] Animal -> Dog overriding speak()
- [ ] Wallet with private __money
- [ ] abstract Employee (abc) with Manager and Clerk

## Day 13 files / exceptions / testing
- [ ] write 3 lines to a file with `with`, read them back
- [ ] safe_int(text) returns int or None
- [ ] 4 assert tests for is_even including 0 and a negative
