class Solution:
    def countCharacters(self, words: list[str], chars: str) -> int:
        total=0
        for word in words:
            available=list(chars)
            ok=True
            for letter in word:
                if letter in available:
                    available.remove(letter)
                else:
                    ok=False
                    break
            if ok==True:
                total+=len(word)
        return total
# Time O(L*C) (L = total letters in words, C = len(chars); 'in' and remove on a list are O(C)).
# Better: count chars once in a dict, compare counts -> O(L + C). Solved With Hints (structure + 'in' fix).
