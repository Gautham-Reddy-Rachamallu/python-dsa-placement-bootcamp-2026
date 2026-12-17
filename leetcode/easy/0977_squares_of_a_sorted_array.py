class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        r=[]
        for i in nums:
            r.append(i**2)
        return sorted(r,key=lambda x: x)
# Time O(n log n), space O(n). Better: two pointers from both ends -> O(n) (taught later, Day 16/18).
