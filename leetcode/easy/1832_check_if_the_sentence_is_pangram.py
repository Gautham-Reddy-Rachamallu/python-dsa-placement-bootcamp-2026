class Solution:
    def checkIfPangram(self, sentence: str) -> bool:
        pangram = len(set(sentence))
        if pangram == 26:
            return True
        else:
            return False
# O(n) time, O(1) space (<= 26 letters in the set)
