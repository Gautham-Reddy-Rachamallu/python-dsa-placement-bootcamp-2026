class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        # Yours: O(n); loops over ALL words and keeps those with i < k.
        # Better: same O(n), but slice the first k words directly - no loop, no if.
        return " ".join(s.split()[:k])
