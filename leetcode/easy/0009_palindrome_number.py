# LeetCode 9 - Palindrome Number (Easy)
# Status: Solved With Hints (hint: x arrives as int, convert with str). 11515/11515 passed.
# Time O(d) for d digits, Space O(d)
class Solution:
    def isPalindrome(self, x: int) -> bool:
        return str(x)[::-1] == str(x)[0:]
