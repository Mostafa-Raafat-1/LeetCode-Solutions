"""
LeetCode 62 - Unique Paths

Difficulty: Medium

Time Complexity: O(m * n)
Space Complexity: O(m * n)

Technique:
- Dynamic Programming
- Top-Down DP
- Recursion + Memoization
"""

# class Solution:
#     def uniquePaths(self, m: int, n: int) -> int:
#         memo = {(1, 1): 1}

#         def dfs(x, y):
#             if x < 1 or y < 1:
#                 return 0

#             if (x, y) in memo:
#                 return memo[(x, y)]

#             memo[(x, y)] = dfs(x - 1, y) + dfs(x, y - 1)
#             return memo[(x, y)]

#         return dfs(n, m)


"""
LeetCode 62 - Unique Paths

Difficulty: Medium

Time Complexity: O(m * n)
Space Complexity: O(m * n)

Technique:
- Dynamic Programming
- Bottom-Up DP
- Tabulation
"""
# class Solution:
#     def uniquePaths(self, m: int, n: int) -> int:
#         memo = {}

#         for y in range(1, m + 1):
#             for x in range(1, n + 1):
#                 if y == 1 or x == 1:
#                     memo[(x, y)] = 1
#                     continue

#                 memo[(x, y)] = memo[(x - 1, y)] + memo[(x, y - 1)]

#         return memo[(x, y)]


"""
LeetCode 62 - Unique Paths

Difficulty: Medium

Time Complexity: O(m * n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Bottom-Up DP
- Space Optimization
"""


class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [1] * n

        for y in range(1, m):
            for x in range(1, n):
                dp[x] = dp[x] + dp[x - 1]

        return dp[n - 1]


print(Solution().uniquePaths(m=3, n=7))
