class Solution:
    def addDigits(self, num: int) -> int:
        # Yours: repeat the digit-sum loop -> about O(d) per pass, a few passes.
        # Better: O(1) using the "digital root" fact: the answer cycles 1..9 with num % 9.
        if num == 0:
            return 0
        return 1 + (num - 1) % 9
