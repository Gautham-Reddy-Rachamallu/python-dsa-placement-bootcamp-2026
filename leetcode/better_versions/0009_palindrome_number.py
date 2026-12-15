class Solution:
    def isPalindrome(self, x: int) -> bool:
        # Yours: str(x)[::-1] -> O(d) time, O(d) extra space (d = digits).
        # Better: reverse only HALF of the number with % 10 and // 10 -> O(d) time, O(1) space, no string.
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        half = 0
        while x > half:
            half = half * 10 + x % 10
            x = x // 10
        return x == half or x == half // 10
