class Solution:
    def countDigits(self, num: int) -> int:
        n = num
        c = 0
        while n > 0:
            val = n % 10
            n = n // 10
            if num % val == 0:
                c = c + 1
        return c
# O(d) time for d digits, O(1) space. num has no 0 digits (constraint)
