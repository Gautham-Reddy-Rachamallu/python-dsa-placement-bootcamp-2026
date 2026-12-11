class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        add = 0
        pro = 1
        while n > 0:
            dig = n % 10
            add = add + dig
            pro = pro * dig
            n = n // 10
        return pro - add
# O(d) time, O(1) space
