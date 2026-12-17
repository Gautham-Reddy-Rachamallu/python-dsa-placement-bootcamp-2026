# LeetCode revision list (after Day 10)

## A. Redo from memory FIRST (needed help or never solved)
| # | Problem | What went wrong | Redo goal |
|---|---------|-----------------|-----------|
| 1784 | Check if Binary String Has at Most One Segment of Ones | IndexError: n[i+1] on the last index (use range(len(n)-1)); wrong pattern ("11" instead of "01"). I gave the answer. NOT solved, not in repo. | Solve it yourself; idea: a second segment starts only when "01" appears |
| 3178 | Find the Child Who Has the Ball After K Seconds | Could not build the back-and-forth formula; solution was shown, you retyped it | From memory: period = 2*(n-1); r = k % period; r if r <= n-1 else period - r |
| 1323 | Maximum 69 Number | Wrong Answer: compared a string char with int 6 (n[i]==6) instead of "6" | Solve again without hints |
| 1160 | Find Words That Can Be Formed by Characters | Made list(chars) once outside the loop; list(word).remove() on a throwaway copy; i[j] on a letter; `is` instead of `in`; returned count not sum of lengths | Redo, then try the dictionary-count version |
| 217 | Contains Duplicate | Idea hinted (compare len(list) with len(set)) | Solve with set; know why it is O(n) |
| 504 | Base 7 | Idea hinted (%7 and //7, build digits backwards, negatives) | Redo; also explain it with base 2 |
| 9 | Palindrome Number | Needed hints | Redo with and without str(); try the reverse-half version |
| 2235, 1523, 1678 | Add Two Integers, Count Odd Numbers in Range, Goal Parser | Solved with hints (key idea given) | Quick redo, 5 minutes each |

## B. Accepted but SLOW or clumsy: rewrite the better version yourself
(see leetcode/better_versions/ for each)
- 1480 Running Sum: O(n^2) -> O(n) (add to a running total)
- 1431 Kids With Candies: max() inside the loop -> compute max once
- 1512 Good Pairs: O(n^2) -> O(n) with a dict of counts
- 2169 Count Operations: step by step -> use // and %
- 258 Add Digits: loops -> O(1) formula 1 + (num-1) % 9 (not taught yet)
- 485 Max Consecutive Ones and 2114 Max Words: list then max() -> keep a best variable
- 1837 Sum of Digits in Base K: build string then loop -> add n % k directly
- 1704 Halves Alike, 771 Jewels and Stones: use `in` on a string/set, one pass
- 977 Squares of a Sorted Array: sort -> two pointers (after Day 16/18)
- 1672 Richest Wealth: list of totals -> best variable
- 905 Sort Array by Parity: sorted -> one pass with two lists

## C. Habits behind the mistakes (check these before submitting)
1. Compare the TYPE: "6" is not 6; str vs int.
2. Index at the edge: n[i+1] needs range(len(n)-1).
3. Best-so-far: start with the first item, replace when the new one is better (greater for max).
4. Make a copy INSIDE the loop when each item needs a fresh one; list(x) creates a copy, changes to it vanish.
5. `in` checks membership; `is` checks same object.
6. Flag, then decide AFTER the loop.
7. Read what the question asks to return (sum vs count).
