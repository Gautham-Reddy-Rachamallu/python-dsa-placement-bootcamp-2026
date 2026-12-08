# LeetCode 2413 - Smallest Even Multiple (Easy). Solved Independently (only constraints given; own derivation on paper). 150/150.
# n odd -> 2n, n even -> n.  n % 2 is 1 for odd, 0 for even.
class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        return n % 2 * n + n   # O(1) time, O(1) space
