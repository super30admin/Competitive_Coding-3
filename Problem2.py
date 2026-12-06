
# Input: nums = [3,1,4,1,5], k = 2
# Output: 2
# Explanation: using Hashmap.
# TC: O(n)
# SC: O(n)

class Solution:
    def findPairs(self, nums: list[int], k: int) -> int:
        counter = {}
        result = 0

        for num in nums:
            counter[num] = counter.get(num, 0) + 1

        for num in counter:
            if k > 0 and num + k in counter:
                result += 1

            if k == 0 and counter[num] > 1:
                result += 1

        return result

nums = [3,1,4,1,5]
k = 2
Output: 2
sol = Solution()
print(sol.findPairs(nums, k))