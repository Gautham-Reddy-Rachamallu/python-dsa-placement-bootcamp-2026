class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        # Yours: two dictionaries -> O(n + m) time, O(n + m) space.
        # Better: one set of jewels + one counter -> O(n + m) time, O(m) space, much shorter.
        j = set(jewels)
        count = 0
        for c in stones:
            if c in j:
                count += 1
        return count
