# Day 8 notes - functions
- def name(params): ... return value. Call with name(args).
- No return gives None. print shows text; return hands back a value you can store (total = add(2,3) is None if add only prints).
- Return several values = one tuple; order matters (stats returned (max, min) so lo got the max).
- Defaults and keyword args: def greet(name, greeting="Hi"); greet(name="Ravi").
- Local scope: variables made inside a function vanish after it ends.
## Mistakes
- is_prime: used n % 2 not n % i, returned True inside the loop, range(2, n-1), returned text for 0/1.
- reverse_string: `for i in len(s)` is a TypeError; strings are immutable, build rev = ch + rev.
- stats: tuple order. Largest(nums) skipped (revisit best-so-far).
