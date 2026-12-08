# LeetCode 2651 - Calculate Delayed Arrival Time (Easy). Solved With Hints (topic named: %). 556/556.
class Solution:
    def findDelayedArrivalTime(self, arrivalTime: int, delayedTime: int) -> int:
        return (arrivalTime + delayedTime) % 24   # O(1) time, O(1) space
