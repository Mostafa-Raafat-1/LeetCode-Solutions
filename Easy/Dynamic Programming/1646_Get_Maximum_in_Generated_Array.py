"""
LeetCode 1646 - Get Maximum in Generated Array

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Bottom-Up (Tabulation)
"""

# class Solution:
#     def getMaximumGenerated(self, n: int) -> int:
#         if n <= 1:
#             return n

#         nums = [0, 1]
#         maximum = 1

#         for i in range(2, n + 1):
#             if i % 2 == 0:
#                 value = nums[i // 2]
#             else:
#                 value = nums[i // 2] + nums[i // 2 + 1]

#             nums.append(value)
#             maximum = max(maximum, value)

#         print(nums)
#         return maximum


"""
LeetCode 1646 - Get Maximum in Generated Array

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Top-Down (Memoization)
- Recursion
"""


class Solution:
    def getMaximumGenerated(self, n: int) -> int:
        if n <= 1:
            return n

        dp = {0: 0, 1: 1}
        maximum = 1

        def generate(i):
            nonlocal maximum

            if i in dp:
                return dp[i]

            if i % 2 == 0:
                dp[i] = generate(i // 2)
            else:
                dp[i] = generate(i // 2) + generate(i // 2 + 1)

            maximum = max(maximum, dp[i])
            return dp[i]

        for i in range(2, n + 1):
            generate(i)

        return maximum
