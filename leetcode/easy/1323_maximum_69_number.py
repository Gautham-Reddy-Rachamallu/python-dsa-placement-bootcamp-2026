class Solution:
    def maximum69Number(self, num: int) -> int:
        n = str(num)
        for i in range(len(n)):
            if n[i] == "6":
                n = n.replace("6", "9", 1)
                break
        return int(n)
# First attempt compared n[i] == 6 (int) with a str char -> never true. Fixed with "6". Solved With Hints.
