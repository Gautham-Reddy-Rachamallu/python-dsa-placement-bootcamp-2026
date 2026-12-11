class Solution:
    def sumBase(self, n: int, k: int) -> int:
        N = ""
        sums = 0
        while n > 0:
            p = n % k
            n = n // k
            N = N + str(p)
        n = int(N)
        while n > 0:
            x = n % 10
            n = n // 10
            sums = sums + x
        return sums
# Works (order of digits does not change the sum; k <= 10 so each digit is one char).
# Simpler: add n % k to sums directly in the first loop. O(log_k n).
