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
