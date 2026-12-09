# Time Complexity : O(m + n)
# Space Complexity : O(1)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. For each row, initiate a new array of length row number with 1s.
#          2. Update the indexes between 0 and last index with sum of two numbers, one above it and one to the left of above number.
#          3. Append the formed array to the res array.

class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        
        i = 1
        res = []
        while i <= numRows:
            curr_arr = [1] * i
            for j in range(i):
                if j != 0 and j != len(curr_arr) - 1:
                    curr_arr[j] = res[i -  2][j] + res[i - 2][j - 1]
            res.append(curr_arr)
            i += 1
        return res





            