# LeetCode 520 - Detect Capital (Easy). Solved Independently (own logic; one typo found by hand trace). 553/553.
class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        n = len(word)
        return word.upper() == word or word.lower() == word or (word[0:1].upper() == word[0:1] and word[1:n].lower() == word[1:n])
