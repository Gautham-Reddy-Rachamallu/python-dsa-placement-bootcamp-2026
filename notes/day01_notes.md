# Day 1 notes - print, comments, errors
- `print(a, b)` puts a space between items (sep=" ") and a newline at the end (end="\n").
- `sep=""` and `end=""` use an EMPTY string: nothing is inserted.
- `#` starts a comment; Python ignores the rest of the line.
- Read errors from the last line. NameError = unknown name. SyntaxError / incomplete input = broken grammar (missing quote or bracket).

## Mistakes and corrections
- Predicted `print("Line","three")` on two lines. Correct: one line, `Line three`.
- `print("x", end="")` then `print("y")` gives `xy`, not `x y`.
- `print("1","2","3",sep="")` gives `123`, not `1 2 3`.
