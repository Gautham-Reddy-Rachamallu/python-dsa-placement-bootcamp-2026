class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        z = {}
        x = {}
        for c in stones:
            z[c] = z.get(c, 0) + 1
        for c in jewels:
            x[c] = x.get(c, 0) + 1
        sums = 0
        for c in z:
            if c in x:
                sums = sums + z[c]
        return sums
# O(n + m). Simpler: count = 0; for c in stones: if c in jewels: count += 1
