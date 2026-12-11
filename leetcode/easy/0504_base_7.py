class Solution:
    def convertToBase7(self, num: int) -> str:
        p = ""
        sign = ""
        if num < 0:
            sign = "-"
        num = abs(num)
        if num == 0:
            return str(num)
        while num != 0:
            n = num % 7
            num = num // 7
            p = p + str(n)
        return sign + p[::-1]
# O(log7 n) time. Key idea (% base, // base) was given as a hint.
