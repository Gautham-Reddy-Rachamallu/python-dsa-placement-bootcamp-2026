class Solution:
    def buildArray(self, nums: List[int]) -> List[int]:
        ans = []
        for i in nums:
            ans.append(nums[i])
        return ans
# O(n). Iterating values v in order gives nums[nums[k]] for each position k.
