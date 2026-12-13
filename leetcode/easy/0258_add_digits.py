class Solution:
    def addDigits(self, num: int) -> int:
        while num > 9:
            sums = 0
            while num > 0:
                p = num % 10
                num = num // 10
                sums = sums + p
            if sums > 9:
                num = sums
            else:
                num = sums
                break
        return num
# Digit-sum loop repeated until 1 digit. Simplify: num = sums (if/else not needed).
