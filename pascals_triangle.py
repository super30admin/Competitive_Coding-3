"""
 You are given an integer numRows.

Return the first numRows of Pascal's triangle.

In Pascal's triangle, each number is the sum of the two numbers directly above it and the first and last number on each row must be equal to 1, as shown below:

Example 1:

Input: numRows = 5
Output: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
Example 2:

Input: numRows = 1
Output: [[1]]

Time Complexity: O(n^2)
Space Complexity: O(n^2)
"""

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        result = []
        for i in range(numRows): #[0, 1, 2, 3, 4]
            temp = []
            for j in range(i + 1): 
                if j == 0 or j == i:
                    temp.append(1)
                else:
                    left = result[i - 1][j - 1]
                    right = result[i - 1][j]
                    temp.append(left + right)
            result.append(temp)
        return result
