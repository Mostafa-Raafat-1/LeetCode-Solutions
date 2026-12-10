"""
LeetCode 118 - Pascal's Triangle

Difficulty: Easy

Time Complexity: O(n^2)
Space Complexity: O(n^2)

Technique:
- Dynamic Array Construction
- Iterative Simulation
"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        if numRows == 1:
            return [[1]]
        if numRows == 2:
            return [[1], [1, 2]]

        rows = [[1], [1, 1]]
        numRows -= 2

        while numRows:
            rows.append([1])

            previous_row = rows[-2]
            for i in range(1, len(previous_row)):
                rows[-1].append(previous_row[i] + previous_row[i - 1])

            rows[-1].append(1)
            numRows -= 1

        return rows


"""
LeetCode 118 - Pascal's Triangle

Difficulty: Easy

Time Complexity: O(n^2)
Space Complexity: O(n^2)

Technique:
- Dynamic Array Construction
- Iterative Simulation
"""


class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        rows = []

        for i in range(numRows):
            current_row = [1]

            if i > 0:
                previous_row = rows[-1]

                for j in range(1, i):
                    current_row.append(previous_row[j - 1] + previous_row[j])

                current_row.append(1)

            rows.append(current_row)

        return rows
