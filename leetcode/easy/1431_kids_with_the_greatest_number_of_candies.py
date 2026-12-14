class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        n = []
        for i in range(len(candies)):
            candies[i] = candies[i] + extraCandies
            if max(candies) == candies[i]:
                n.append(True)
            else:
                n.append(False)
            candies[i] = candies[i] - extraCandies
        return n
# O(n^2) because max() is inside the loop. Better: m = max(candies) once; candies[i] + extraCandies >= m.
