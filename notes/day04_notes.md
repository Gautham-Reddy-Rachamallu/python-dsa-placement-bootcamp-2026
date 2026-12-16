# Day 4 notes - conditions
- if/elif/else: chain stops at first True; separate ifs all run. Colon + 4-space indent required.
- and / or / not; chained compare `0 <= x <= 100`. `x == 1 or 2` is a bug; write `x == 1 or x == 2`.
- Ties: use <= / >= when equal values are possible (largest of 3 bug with 5,5,3).
- Compare passwords as text; int(text) can crash with ValueError. Edge cases: age 0.
- Bounce pattern: r = k % (2*(n-1)); r if r <= n-1 else period - r.
