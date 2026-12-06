
# Input : numRows = 5

# TC: O(n^2)
# SC: O(1)

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        res = [[1]]

        for i in range(numRows-1):
            row = []

            for j in range(len(res[-1])+1):
                prevRow = res[-1]
                if j == 0 or j == len(res[-1]):
                    row.append(1)
                else:
                    row.append(prevRow[j] + prevRow[j-1])

            res.append(row)

        return res

numRows = 5
sol = Solution()
print(sol.generate(numRows))