"""
LeetCode 1137 - N-th Tribonacci Number

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(1)

Technique:
- Dynamic Programming
- Bottom-Up (Tabulation)
- Space Optimization
"""


class Solution:
    def tribonacci(self, n: int) -> int:
        if n in (0, 1):
            return n

        prev3, prev2, prev1 = 0, 0, 1

        for _ in range(2, n):
            prev3, prev2, prev1 = prev2, prev1, prev3 + prev2 + prev1

        return prev3 + prev2 + prev1


"""
LeetCode 1137 - N-th Tribonacci Number

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Top-Down (Memoization)
- Recursion
"""
# class Solution:
#     def tribonacci(self, n: int) -> int:
#         def get_tribonacci(n, dp):
#             if n in (0, 1):
#                 return n

#             if n == 2:
#                 return 1

#             if n in dp:
#                 return dp[n]

#             dp[n] = (
#                 get_tribonacci(n - 1, dp)
#                 + get_tribonacci(n - 2, dp)
#                 + get_tribonacci(n - 3, dp)
#             )

#             return dp[n]

#         return get_tribonacci(n, {})
