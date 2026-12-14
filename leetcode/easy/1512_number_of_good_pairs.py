class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        count = 0
        for i in range(len(nums)):
            for j in range(len(nums)):
                if nums[i] == nums[j] and j > i:
                    count = count + 1
        return count
# O(n^2). Better: for j in range(i + 1, len(nums)) and drop the j > i test.
