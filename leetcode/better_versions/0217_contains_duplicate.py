class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Yours: O(n) time, O(n) space. Already the best common approach; this is just cleaner.
        return len(nums) != len(set(nums))
