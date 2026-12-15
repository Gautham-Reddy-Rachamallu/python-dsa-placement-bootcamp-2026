class Solution:
    def average(self, salary: List[int]) -> float:
        # Yours: O(n) but scans the list 5 times (max, min, 2 removes, sum) and changes the input.
        # Better: O(n), 3 simple passes, no change to the input, and it also works with duplicates.
        return (sum(salary) - max(salary) - min(salary)) / (len(salary) - 2)
