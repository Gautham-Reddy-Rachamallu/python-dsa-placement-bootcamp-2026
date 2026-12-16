# Day 9 notes - lambda, map, filter, *args, **kwargs
- lambda x: expression. One expression, returns automatically. add = lambda a, b: a + b.
- sorted(list, key=lambda w: len(w)): key gives each item a score; sorting happens by score; returns the original items. Ties keep original order.
- map(f, list) changes every item; filter(f, list) keeps items where f is True; wrap in list(...).
- *args = tuple of extra positional values; **kwargs = dict of labelled values. Order: normal, *args, **kwargs.
- One-item tuple prints with a comma: (6,).
## Mistakes
- biggest(*args): compared best > args[i] (reversed), so it found the smallest. Replace when new number is GREATER.
