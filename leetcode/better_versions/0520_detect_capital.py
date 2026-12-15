class Solution:
    def detectCapitalUse(self, word: str) -> bool:
        # Yours: O(n) with several slices and comparisons.
        # Better: same O(n) but shorter and easier to read using built-in string checks.
        return word.isupper() or word.islower() or word[1:].islower()
