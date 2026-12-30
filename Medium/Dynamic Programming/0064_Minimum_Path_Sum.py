"""
LeetCode 64 - Minimum Path Sum

Difficulty: Medium

Time Complexity: O(m * n)
Space Complexity: O(m * n)

Technique:
- Dynamic Programming
- Top-Down DP (Memoization)
- DFS
"""

# class Solution:
#     def minPathSum(self, grid: list[list[int]]) -> int:
#         m, n = len(grid), len(grid[0])
#         memo = {}

#         def dfs(i, j):
#             if i == 0 and j == 0:
#                 return grid[0][0]

#             if i < 0 or j < 0:
#                 return float("inf")

#             if (i, j) not in memo:
#                 memo[(i, j)] = grid[i][j] + min(dfs(i - 1, j), dfs(i, j - 1))

#             return memo[(i, j)]

#         return dfs(m - 1, n - 1)


"""
LeetCode 64 - Minimum Path Sum

Difficulty: Medium

Time Complexity: O(m * n)
Space Complexity: O(m * n)

Technique:
- Dynamic Programming
- Bottom-Up DP (Tabulation)
"""
# class Solution:
#     def minPathSum(self, grid: list[list[int]]) -> int:
#         m, n = len(grid), len(grid[0])
#         dp = {}

#         for i in range(m):
#             for j in range(n):
#                 if i == 0 and j == 0:
#                     dp[(i, j)] = grid[i][j]
#                     continue

#                 top = dp.get((i - 1, j), float("inf"))
#                 left = dp.get((i, j - 1), float("inf"))

#                 dp[(i, j)] = grid[i][j] + min(top, left)

#         return dp[(m - 1, n - 1)]


"""
LeetCode 64 - Minimum Path Sum

Difficulty: Medium

Time Complexity: O(m * n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Bottom-Up DP (Tabulation)
- Space Optimization
"""
# class Solution:
#     def minPathSum(self, grid: list[list[int]]) -> int:
#         m, n = len(grid), len(grid[0])
#         dp = [float("inf")] * n
#         dp[0] = 0

#         for i in range(m):
#             for j in range(n):
#                 if j == 0:
#                     dp[j] = grid[i][j] + dp[j]

#                 else:
#                     dp[j] = grid[i][j] + min(dp[j - 1], dp[j])

#         return dp[-1]
