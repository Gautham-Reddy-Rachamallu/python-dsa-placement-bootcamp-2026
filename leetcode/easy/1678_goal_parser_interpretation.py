# LeetCode 1678 - Goal Parser Interpretation (Easy)
# Status: Solved With Hints (hints: use replace; return not print). 105/105 passed.
# Time O(n), Space O(n)
class Solution:
    def interpret(self, command: str) -> str:
        return command.replace("()", "o").replace("(al)", "al")
