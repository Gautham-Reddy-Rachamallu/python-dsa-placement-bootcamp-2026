# LeetCode 2525 - Categorize Box According to Criteria (Easy). Solved Independently (topic only). 50/50.
class Solution:
    def categorizeBox(self, length: int, width: int, height: int, mass: int) -> str:
        bulky = length >= 10**4 or width >= 10**4 or height >= 10**4 or length*width*height >= 10**9
        heavy = mass >= 100
        if bulky and heavy: return "Both"
        if not bulky and not heavy: return "Neither"
        if bulky: return "Bulky"
        return "Heavy"
