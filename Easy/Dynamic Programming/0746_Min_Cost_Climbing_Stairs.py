"""
LeetCode 746 - Min Cost Climbing Stairs

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Top-Down (Memoization)
- Recursion
"""


class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        def minCost(i, dp):
            if i >= len(cost):
                return 0

            if i in dp:
                return dp[i]

            dp[i] = cost[i] + min(minCost(i + 1, dp), minCost(i + 2, dp))

            return dp[i]

        dp = {}

        return min(minCost(0, dp), minCost(1, dp))


"""
LeetCode 746 - Min Cost Climbing Stairs

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(1)

Technique:
- Dynamic Programming
- Bottom-Up (Tabulation)
- Space Optimization
"""
# class Solution:
#     def minCostClimbingStairs(self, cost: list[int]) -> int:
#         last = 0
#         before_last = 0

#         for price in cost:
#             last, before_last = min(before_last, last) + price, last

#         return min(last, before_last)


print(Solution().minCostClimbingStairs([10, 15, 20]))
