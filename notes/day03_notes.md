# Day 3 notes - strings
- Index from 0; `s[-1]` is last. `len(s)`. Out of range -> IndexError. Strings are immutable (TypeError on `s[0] = "x"`).
- Slicing `s[start:stop:step]`: stop excluded. `s[::-1]` reverses. `s[-3:]` last 3.
- Methods return NEW strings: upper, lower, strip, replace, split, count, find (-1 if missing). Store the result.
- f-string: `f"{expr}"`; text outside braces is literal.
## Mistakes
- Used `word(n)` (call) instead of `word[n]` (index).
- Forgot the f-string and brackets on first try of Q7.

## LeetCode lessons (Day 3)
- LeetCode checks the RETURN value; print shows in Stdout but the output is null.
- Jupyter input() gives str, LeetCode gives the declared type (int for #9): convert with str().
