"""
LeetCode 338 - Counting Bits

Difficulty: Easy

Time Complexity: O(n)
Space Complexity: O(n)

Technique:
- Dynamic Programming
- Bit Manipulation
- Bottom-Up (Tabulation)
"""


class Solution:
    def countBits(self, n: int) -> list[int]:
        result = [0]

        for i in range(1, n + 1):
            half_count = result[i // 2]
            result.append(half_count + (i % 2))

        return result
