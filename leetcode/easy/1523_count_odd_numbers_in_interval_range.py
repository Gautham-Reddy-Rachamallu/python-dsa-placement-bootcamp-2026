# LeetCode 1523 - Count Odd Numbers in an Interval Range (Easy)
# Status: Solved With Hints (hint: odds up to high minus odds before low)
# Time O(1), Space O(1)
class Solution:
    def countOdds(self, low: int, high: int) -> int:
        return (1 + high) // 2 - low // 2
