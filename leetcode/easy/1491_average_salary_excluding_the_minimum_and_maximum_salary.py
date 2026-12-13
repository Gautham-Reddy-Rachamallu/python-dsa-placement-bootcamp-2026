class Solution:
    def average(self, salary: List[int]) -> float:
        maxi = max(salary)
        mini = min(salary)
        salary.remove(maxi)
        salary.remove(mini)
        return sum(salary) / len(salary)
# Works because salaries are unique. O(n).
