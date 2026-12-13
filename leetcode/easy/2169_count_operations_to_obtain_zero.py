class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        count = 0
        while not (num1 == 0 or num2 == 0):
            if num1 >= num2:
                num1 = num1 - num2
                count = count + 1
            else:
                num2 = num2 - num1
                count = count + 1
        return count
# Simulation; worst case O(max/min) steps (limits up to 1e5).
