class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        m=[]
        n=s.split()
        for i in range(len(n)):
            if i<k:
                m.append(n[i])
        return " ".join(m)
# Time O(n), space O(n). Better: slice the list -> " ".join(s.split()[:k]) (same O(n), no loop over all words).
