class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        # Yours: O(n^2) - two loops over the list.
        # Better: O(n) - keep a dictionary of how many times each value was seen so far.
        # Every new copy of x forms one new good pair with each earlier copy.
        seen = {}
        pairs = 0
        for x in nums:
            pairs += seen.get(x, 0)
            seen[x] = seen.get(x, 0) + 1
        return pairs
