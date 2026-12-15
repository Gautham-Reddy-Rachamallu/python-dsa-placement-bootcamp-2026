class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        # Yours: O(total chars) time, O(n) space (list of counts).
        # Better: same time, O(1) extra count list - keep 'best so far'.
        best = 0
        for s in sentences:
            words = len(s.split())
            if words > best:
                best = words
        return best
