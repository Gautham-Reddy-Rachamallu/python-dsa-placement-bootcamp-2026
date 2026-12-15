class Solution:
    def mostWordsFound(self, sentences: List[str]) -> int:
        m = []
        for i in sentences:
            n = i.split()
            m.append(len(n))
        return max(m)
# O(total chars). Practise: keep best = 0 and update, no list.
