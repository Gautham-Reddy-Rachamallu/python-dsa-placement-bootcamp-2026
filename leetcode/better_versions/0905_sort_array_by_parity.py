class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        # Yours: sorted with key x % 2 -> O(n log n) time. Clever and correct.
        # Better: only two groups exist, so no sorting is needed -> O(n) time, O(n) space.
        evens = []
        odds = []
        for x in nums:
            if x % 2 == 0:
                evens.append(x)
            else:
                odds.append(x)
        return evens + odds
