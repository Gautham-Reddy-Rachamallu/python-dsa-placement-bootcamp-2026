# Day 6 notes - lists
- list = ordered, mutable: [1, "a", 2.5]. Index from 0, negative from the end; valid indexes 0..len-1 (else IndexError). a[i] is O(1).
- Slicing a[start:stop] makes a new list (stop excluded), a[::-1] reversed copy.
- append (end, O(1)), insert(i,x), remove(value), pop() / pop(i) returns item, count, index, in (O(n)), len, sum, max, min.
- for x in a (values) vs for i in range(len(a)) (indexes: use when position needed). range(len(a)+1) -> IndexError.
- Patterns: total, count matches, build new list with append. Max: start 'biggest' at first item, update if bigger.
- Strings immutable (TypeError on s[0]=..), lists mutable.
