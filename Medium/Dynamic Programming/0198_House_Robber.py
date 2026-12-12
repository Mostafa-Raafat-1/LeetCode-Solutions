"""
LeetCode 198 - House Robber

Difficulty: Medium

Time Complexity: O(n)
Space Complexity: O(1)

Technique:
- Dynamic Programming (Bottom-Up)
- Space Optimization
"""


class Solution:
    def rob(self, nums: list[int]) -> int:
        rob = 0
        skip = 0

        for amount in nums:
            rob, skip = skip + amount, max(rob, skip)

        return max(rob, skip)
