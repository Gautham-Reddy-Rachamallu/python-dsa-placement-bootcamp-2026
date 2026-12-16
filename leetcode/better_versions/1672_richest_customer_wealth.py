class Solution:
    def maximumWealth(self, accounts: List[List[int]]) -> int:
        # Yours: O(rows*cols) time, O(rows) space (list of every total).
        # Better: same time, O(1) space - keep only the best total so far.
        best = 0
        for row in accounts:
            total = sum(row)
            if total > best:
                best = total
        return best
