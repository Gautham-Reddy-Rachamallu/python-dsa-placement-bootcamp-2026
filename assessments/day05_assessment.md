# Day 5 assessment - loops
Score: 88/100 (assessment 7.5/8, exercises 6/6 after prime fix, both LeetCode independent)
- Q2: body runs 3 times (i=0,2,4); condition is checked 4 times. Trace was right.
- Q5: first fix n=n+1 was wrong; correct n=n-1 (variable must move toward stop condition).
- Q7: "prime" can only be decided after the whole loop; "not prime" can break early.
Weak areas: counting loop iterations vs condition checks, loop variable direction, prime flag logic (fixed), reverse as a number (120 -> 21).
