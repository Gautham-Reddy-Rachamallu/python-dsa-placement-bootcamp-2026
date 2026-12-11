class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        n = len(s)
        a = s[0:n//2].lower()
        b = s[n//2:n].lower()
        c1 = 0
        c2 = 0
        for i in range(0, n//2):
            if a[i] == "a" or a[i] == "e" or a[i] == "o" or a[i] == "u" or a[i] == "i":
                c1 = c1 + 1
            if b[i] == "a" or b[i] == "e" or b[i] == "o" or b[i] == "u" or b[i] == "i":
                c2 = c2 + 1
        return c1 == c2
# O(n) time, O(n) space for the two slices.
