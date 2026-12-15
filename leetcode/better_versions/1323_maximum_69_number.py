class Solution:
    def maximum69Number(self, num: int) -> int:
        # Yours: O(d) with an extra loop + break.
        # Better: same O(d). replace(..., 1) already changes only the FIRST 6, so no loop is needed.
        return int(str(num).replace("6", "9", 1))
