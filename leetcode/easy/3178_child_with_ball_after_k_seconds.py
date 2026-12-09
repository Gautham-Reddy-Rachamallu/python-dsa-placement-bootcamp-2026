# LeetCode 3178 - Find the Child Who Has the Ball After K Seconds (Easy)
# Status: Attempted (solution shown after long attempt). Accepted 803/803 after retyping. REVISIT ~Dec 12 from memory.
# Pattern: bounce back and forth -> % period, then mirror. O(1) time/space.
class Solution:
    def numberOfChild(self, n: int, k: int) -> int:
        period = 2 * (n - 1)
        r = k % period
        if r <= n - 1:
            return r
        else:
            return period - r
