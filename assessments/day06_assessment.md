# Day 6 assessment - lists
Provisional score: 86/100 (assessment 8/8 after Q8 fix, exercises 5/6 with Ex3 pending, LeetCode 1480 + 1295 independent)
- Q7: strings immutable (TypeError on s[0]=...), lists mutable.
- Q8: first draft missed sums=0 and used len(list); fixed.
- Ex3 (largest number): first attempt compared neighbours and mutated the list; redo with a 'biggest' variable (start with first item, not 0). Pending.
- Ex1: forgot "own line" (used end=" ").
- #1480 solved in O(n^2); O(n) running total version is an optional challenge.
Weak areas: building a loop from scratch (max), setup variables (init to 0), not mutating the list while reading it.
