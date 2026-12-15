class Solution:
    def sumBase(self, n: int, k: int) -> int:
        # Yours: O(log_k n) but builds a string and then loops again.
        # Better: same O(log_k n), one loop, O(1) space - add each base-k digit as you extract it.
        total = 0
        while n > 0:
            total += n % k
            n = n // k
        return total
