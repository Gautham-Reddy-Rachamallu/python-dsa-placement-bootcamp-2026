# Day 10 notes - comprehensions, iterators, generators
- List comprehension: [what for x in iterable if condition]. It BUILDS the list; never use append inside it.
- [..] makes a list now; (x for x in ..) makes a generator (no tuple comprehension; use tuple(...)).
- iterable = can be looped (list, str, tuple, dict, set). iterator = made by iter(), gives next item with next(), one way, used up after one pass. StopIteration when finished.
- for loop = iter() once, next() repeatedly, stops quietly on StopIteration. map/filter are iterators.
- generator function: yield pauses and remembers its place; the 4th next() after the last yield raises StopIteration (it is an error, not a yielded value). Uses little memory: makes items only when asked.
## Mistakes
- print(comp) of [r.append(..) for ..] gives [None, None, None].
- Said (x for x in range(3)) makes a tuple; it is a generator.
- evens: i += 1 with an if works but i += 2 does half the passes.
- LeetCode 1160: list(chars) made inside the loop copies each time; use one copy per word. `is` vs `in`.
