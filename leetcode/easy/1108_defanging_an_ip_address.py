# LeetCode 1108 - Defanging an IP Address (Easy). Solved With Hints (topic named: replace). 62/62.
class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace(".", "[.]")   # O(n) time, O(n) space
