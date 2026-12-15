class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        # Yours: O(n) time but O(n) extra space (list of runs) and it changes the input.
        # Better: O(n) time, O(1) space with a 'best so far' variable.
        best = 0
        count = 0
        for x in nums:
            if x == 1:
                count += 1
                if count > best:
                    best = count
            else:
                count = 0
        return best
