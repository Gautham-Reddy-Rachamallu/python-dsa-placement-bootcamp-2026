class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        answer=[]
        for i in range(len(prices)):
            discount=0
            for j in range(i+1,len(prices)):
                if prices[j]<=prices[i]:
                    discount=prices[j]
                    break
            answer.append(prices[i]-discount)
        return answer
# Time O(n^2) worst case, space O(n) for the answer. Better: monotonic stack -> O(n) (taught Day 21).
