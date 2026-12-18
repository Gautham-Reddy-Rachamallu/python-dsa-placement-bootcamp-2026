class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        # Yours: for every price, scan to the right -> O(n^2) worst case.
        # Better: a stack of indexes whose discount is not found yet. When a price <= the price at the
        # top of the stack appears, it is that item's discount. Each index enters and leaves once -> O(n).
        # (Monotonic stack: preview only, taught properly on Day 21.)
        answer = prices[:]
        stack = []
        for i in range(len(prices)):
            while stack and prices[i] <= prices[stack[-1]]:
                answer[stack.pop()] -= prices[i]
            stack.append(i)
        return answer
