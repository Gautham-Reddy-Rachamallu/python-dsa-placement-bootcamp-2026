class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        return sorted(nums,key=lambda x: x%2)
# Time O(n log n), space O(n). Better: one pass with two lists -> O(n) time.
