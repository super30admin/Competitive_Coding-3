# Time Complexity : O(n)
# Space Complexity : O(n)
# Did this code successfully run on Leetcode : Yes
# Any problem you faced while coding this : No
#Approach: 1. Check k value, for k == 0, each unique number with freq greater than or equal to 2 makes a pair.
#          2. For any k greater than 0, we check either num + k or num - k in the freq map and increment the count by one. Chossing either avoids duplicate pairs.

from collections import Counter
class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        count = 0
        freqNums = Counter(nums)

        if k == 0:
            for freq in freqNums.values():
                if freq >= 2:
                    count += 1
        
        elif k > 0:
            for num in freqNums.keys():
                if num + k in freqNums:
                    count += 1
        return count
