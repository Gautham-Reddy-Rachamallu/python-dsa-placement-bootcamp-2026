class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        count = 0
        n = []
        nums.append(0)
        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                n.append(count)
                count = 0
        return max(n)
# Appended a 0 so the last run is saved. Better: keep 'best' instead of a list (no max()).
