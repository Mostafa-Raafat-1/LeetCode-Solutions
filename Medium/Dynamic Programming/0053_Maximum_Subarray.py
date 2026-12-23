"""
LeetCode 53 - Maximum Subarray

Difficulty: Medium

Time Complexity: O(n)
Space Complexity: O(1)

Technique:
- Dynamic Programming
- Kadane's Algorithm
"""


class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        current_subarray_sum = nums[0]
        max_subarray_sum = nums[0]

        for i in range(1, len(nums)):
            current_subarray_sum = max(current_subarray_sum + nums[i], nums[i])
            max_subarray_sum = max(max_subarray_sum, current_subarray_sum)

        return max_subarray_sum
