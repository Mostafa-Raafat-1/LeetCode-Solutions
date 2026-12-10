"""
LeetCode 322 - Coin Change

Difficulty: Medium

Time Complexity: O(amount * len(coins))
Space Complexity: O(amount)

Technique:
- Dynamic Programming
- Bottom-Up (Tabulation)
"""

# class Solution:
#     def coinChange(self, coins: list[int], amount: int) -> int:
#         dp = {0: 0}

#         for sub_amount in range(1, amount + 1):
#             minimum = float("inf")

#             for coin in coins:
#                 if coin > sub_amount:
#                     continue

#                 remainder = sub_amount - coin

#                 value = dp.get(remainder, -1)
#                 if value != -1:
#                     minimum = min(minimum, value + 1)

#             if minimum != float("inf"):
#                 dp[sub_amount] = minimum

#         return dp.get(amount, -1)


"""
LeetCode 322 - Coin Change

Difficulty: Medium

Time Complexity: O(amount * len(coins))
Space Complexity: O(amount)

Technique:
- Dynamic Programming
- Top-Down (Memoization)
- Recursion
"""
"""Can hit python's recursion depth limit"""
# class Solution:
#     def coinChange(self, coins: list[int], amount: int) -> int:
#         dp = {0: 0}

#         def find_min(sub_amount):
#             nonlocal dp

#             if sub_amount in dp:
#                 return dp[sub_amount]

#             minimum = float("inf")

#             for coin in coins:
#                 if coin > sub_amount:
#                     continue

#                 value = find_min(sub_amount - coin)

#                 if value != -1:
#                     minimum = min(minimum, value + 1)

#             dp[sub_amount] = minimum if minimum != float("inf") else -1
#             return dp[sub_amount]

#         return find_min(amount)


"""
LeetCode 322 - Coin Change

Difficulty: Medium

Time Complexity: O(amount * len(coins))
Space Complexity: O(amount)

Technique:
- Dynamic Programming
- Bottom-Up (Tabulation)
- Array-Based DP
"""
# class Solution:
#     def coinChange(self, coins: list[int], amount: int) -> int:
#         dp = [float("inf")] * (amount + 1)
#         dp[0] = 0

#         for sub_amount in range(1, amount + 1):
#             for coin in coins:
#                 if coin <= sub_amount:
#                     dp[sub_amount] = min(dp[sub_amount], dp[sub_amount - coin] + 1)

#         return dp[amount] if dp[amount] != float("inf") else -1
