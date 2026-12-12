class Solution:
    def runningSum(self, nums: List[int]) -> List[int]:
        new = []
        for i in range(len(nums)):
            s = 0
            for j in range(i + 1):
                s = nums[j] + s
            new.append(s)
        return new
# O(n^2). TODO optional: O(n) by adding nums[i] to the previous running sum.
