# Day 5 notes - loops
- for i in range(a,b,step): stops BEFORE b. range(5)=0..4, range(1,6)=1..5.
- while: condition checked before each run; body must move variable toward stopping (infinite loop otherwise).
- break exits loop; continue skips rest of this pass. Digit loop: n%10 last digit, n//10 drop it.
- Nested loops: inner runs fully per outer pass; O(n^2). print(end="") keeps same line.
- Prime: flag is_prime=True, set False + break on divisor, print AFTER loop. Do not print "prime" inside loop after one test.
- LeetCode: 1342 halve if even else subtract 1; 2520 digit loop, keep original num.
