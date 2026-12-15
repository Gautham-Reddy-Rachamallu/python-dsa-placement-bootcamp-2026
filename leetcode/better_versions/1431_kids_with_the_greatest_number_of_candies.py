class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        # Yours: O(n^2) because max(candies) runs inside the loop (and the input is changed).
        # Better: O(n) - find the max ONCE, then compare each kid.
        m = max(candies)
        result = []
        for c in candies:
            result.append(c + extraCandies >= m)
        return result
