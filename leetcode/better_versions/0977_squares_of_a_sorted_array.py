class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        # Yours: square everything then sort -> O(n log n) time, O(n) space.
        # Better: the input is already sorted, so the biggest square is at the LEFT or RIGHT end.
        # Two pointers fill the answer from the back -> O(n) time, O(n) space.
        n = len(nums)
        result = [0] * n
        left, right = 0, n - 1
        for pos in range(n - 1, -1, -1):
            if abs(nums[left]) > abs(nums[right]):
                result[pos] = nums[left] ** 2
                left += 1
            else:
                result[pos] = nums[right] ** 2
                right -= 1
        return result
