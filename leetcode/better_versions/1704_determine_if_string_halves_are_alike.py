class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        # Yours: O(n) time, O(n) space (two sliced + lowercased copies).
        # Better: O(n) time, O(1) space - one pass, one counter (+1 first half, -1 second half).
        vowels = "aeiouAEIOU"
        half = len(s) // 2
        balance = 0
        for i in range(len(s)):
            if s[i] in vowels:
                if i < half:
                    balance += 1
                else:
                    balance -= 1
        return balance == 0
