# Day 1 notes - print, comments, errors
- `print(a, b)` puts a space between items (sep=" ") and a newline at the end (end="\n").
- `sep=""` and `end=""` use an EMPTY string: nothing is inserted.
- `#` starts a comment; Python ignores the rest of the line.
- Read errors from the last line. NameError = unknown name. SyntaxError / incomplete input = broken grammar (missing quote or bracket).

## Mistakes and corrections
- Predicted `print("Line","three")` on two lines. Correct: one line, `Line three`.
- `print("x", end="")` then `print("y")` gives `xy`, not `x y`.
- `print("1","2","3",sep="")` gives `123`, not `1 2 3`.

# Day 2 notes - variables, types, input, operators
- Variable = name pointing to a value. `=` assigns, `==` compares.
- Names: letters/digits/_, not starting with a digit, no spaces, not a keyword (class, for, if...).
- Types: int, float, str, bool. `type(x)` shows it. `int()`, `float()`, `str()` convert.
- `input()` always returns str. `"3" + 4` -> TypeError; `"3" + "4"` -> "34"; `"4" * 2` -> "44" (repeat).
- `//` floor divide, `%` remainder, `/` always float, `**` power. Even check: `n % 2 == 0`.
## Mistakes
- Said `17 % 5` was 3.4 (that is 17/5); correct is 2.
- Said `"4" * 2` is an error; it repeats the string.
- Said `age + 1` concatenates; it raises TypeError.
- Missed `class` as a reserved keyword.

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

# Day 4 notes - conditions
- if/elif/else: chain stops at first True; separate ifs all run. Colon + 4-space indent required.
- and / or / not; chained compare `0 <= x <= 100`. `x == 1 or 2` is a bug; write `x == 1 or x == 2`.
- Ties: use <= / >= when equal values are possible (largest of 3 bug with 5,5,3).
- Compare passwords as text; int(text) can crash with ValueError. Edge cases: age 0.
- Bounce pattern: r = k % (2*(n-1)); r if r <= n-1 else period - r.

# Day 5 notes - loops
- for i in range(a,b,step): stops BEFORE b. range(5)=0..4, range(1,6)=1..5.
- while: condition checked before each run; body must move variable toward stopping (infinite loop otherwise).
- break exits loop; continue skips rest of this pass. Digit loop: n%10 last digit, n//10 drop it.
- Nested loops: inner runs fully per outer pass; O(n^2). print(end="") keeps same line.
- Prime: flag is_prime=True, set False + break on divisor, print AFTER loop. Do not print "prime" inside loop after one test.
- LeetCode: 1342 halve if even else subtract 1; 2520 digit loop, keep original num.

# Day 6 notes - lists
- list = ordered, mutable: [1, "a", 2.5]. Index from 0, negative from the end; valid indexes 0..len-1 (else IndexError). a[i] is O(1).
- Slicing a[start:stop] makes a new list (stop excluded), a[::-1] reversed copy.
- append (end, O(1)), insert(i,x), remove(value), pop() / pop(i) returns item, count, index, in (O(n)), len, sum, max, min.
- for x in a (values) vs for i in range(len(a)) (indexes: use when position needed). range(len(a)+1) -> IndexError.
- Patterns: total, count matches, build new list with append. Max: start 'biggest' at first item, update if bigger.
- Strings immutable (TypeError on s[0]=..), lists mutable.

# Day 7 notes - tuples, sets, dicts
- tuple (1,2): immutable, indexable, unpacking a, b = t, swap a, b = b, a; one item needs a comma (5,).
- set {..}: unique, unordered, no indexing; add/remove/discard; | union, & intersection, - difference; empty set is set(); x in set ~ O(1).
- dict {k: v}: key lookup d[k] (KeyError if missing), d.get(k, default), k in d checks keys; items(); counting pattern d[x] = d.get(x, 0) + 1.
- Strings are immutable: s.lower() returns a new string, store it back.

---
## Days 8-9 quick notes
- Function: def name(params): ... return value. No return gives None. Return several values = a tuple, order matters.
- lambda x: expression (one expression, returns automatically). sorted(list, key=lambda w: len(w)) sorts by the key score.
- map(f, list) changes every item; filter(f, list) keeps items where f is True; wrap in list(...).
- *args = tuple of extra positional values; **kwargs = dict of labelled values. Order: normal, *args, **kwargs.
- One-item tuple prints with a comma: (6,).
