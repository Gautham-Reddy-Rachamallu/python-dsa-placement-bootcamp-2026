class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        # Yours: O(n^2) - the sum starts again from 0 for every position.
        # Better: O(n) - each running sum is the previous running sum + the current number.
        result = []
        total = 0
        for x in nums:
            total = total + x
            result.append(total)
        return result
