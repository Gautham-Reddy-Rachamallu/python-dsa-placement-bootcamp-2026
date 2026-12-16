# Day 7 notes - tuples, sets, dicts
- tuple (1,2): immutable, indexable, unpacking a, b = t, swap a, b = b, a; one item needs a comma (5,).
- set {..}: unique, unordered, no indexing; add/remove/discard; | union, & intersection, - difference; empty set is set(); x in set ~ O(1).
- dict {k: v}: key lookup d[k] (KeyError if missing), d.get(k, default), k in d checks keys; items(); counting pattern d[x] = d.get(x, 0) + 1.
- Strings are immutable: s.lower() returns a new string, store it back.
