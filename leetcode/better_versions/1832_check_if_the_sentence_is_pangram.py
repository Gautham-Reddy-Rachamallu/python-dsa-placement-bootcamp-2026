class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        # Yours: O(n) time, O(1) space. Already optimal; this is the one-line version.
        return len(set(sentence)) == 26
