"""
LeetCode 1025 - Divisor Game

Difficulty: Easy

Time Complexity: O(1)
Space Complexity: O(1)
"""


class Solution:
    def divisorGame(self, n: int) -> bool:
        if n % 2 == 0:
            return True

        return False
