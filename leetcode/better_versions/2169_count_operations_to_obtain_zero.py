class Solution:
    def countOperations(self, num1: int, num2: int) -> int:
        # Yours: one subtraction per step -> up to O(max/min) steps (e.g. 100000 and 1).
        # Better: O(log(min)) - subtract many times at once with // and %, like Euclid's gcd.
        count = 0
        while num1 != 0 and num2 != 0:
            if num1 >= num2:
                count += num1 // num2
                num1 = num1 % num2
            else:
                count += num2 // num1
                num2 = num2 % num1
        return count
