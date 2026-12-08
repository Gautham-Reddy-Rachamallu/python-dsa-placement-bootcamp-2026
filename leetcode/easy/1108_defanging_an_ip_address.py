# LeetCode 1108 - Defanging an IP Address (Easy). Solved Independently (topic hint only; already knew replace). 62/62.
class Solution:
    def defangIPaddr(self, address: str) -> str:
        return address.replace(".", "[.]")   # O(n) time, O(n) space
