class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        if not (len(nums) == len(set(nums))):
            return True
        else:
            return False
# O(n) time, O(n) space. One-liner: return len(nums) != len(set(nums)). Idea hinted -> Solved With Hints.
