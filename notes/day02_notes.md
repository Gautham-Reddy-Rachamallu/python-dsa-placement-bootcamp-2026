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
