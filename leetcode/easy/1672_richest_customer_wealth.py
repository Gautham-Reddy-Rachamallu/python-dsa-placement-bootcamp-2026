class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        m=[]
        for i in accounts:
            money=0
            for j in range(len(i)):
                money+=i[j]
            m.append(money)
        return max(m)
# Time O(rows*cols), space O(rows). Better: keep a 'best' variable instead of the list m -> O(1) space.
