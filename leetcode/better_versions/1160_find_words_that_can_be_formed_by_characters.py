class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        # Yours: O(L*C) - 'in' and remove() scan the list of chars for every letter.
        # Better: count the letters of chars ONCE in a dictionary, then for each word
        # check count(letter in word) <= count(letter in chars) -> O(L + C) time.
        have = {}
        for c in chars:
            have[c] = have.get(c, 0) + 1
        total = 0
        for word in words:
            need = {}
            for c in word:
                need[c] = need.get(c, 0) + 1
            ok = True
            for c in need:
                if need[c] > have.get(c, 0):
                    ok = False
                    break
            if ok:
                total += len(word)
        return total
