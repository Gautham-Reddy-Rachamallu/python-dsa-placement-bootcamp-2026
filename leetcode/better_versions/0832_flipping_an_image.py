class Solution:
    def flipAndInvertImage(self, image: List[List[int]]) -> List[List[int]]:
        # Yours: O(n^2) time, O(n^2) space. Time cannot be beaten (every cell must be read).
        # Better: reverse and invert in one step with 1 - x (0 becomes 1, 1 becomes 0).
        return [[1 - x for x in row[::-1]] for row in image]
