# Time Complexity :O(n)
# Space Complexity :o(n)
# Did this code successfully run on Leetcode :Yes
# Any problem you faced while coding this :skipping duplicates


# Intution
#Maintain a counter where we can access values which are keys. 
#When the value of each key + k is found in map, we can increase the count. 
#When k = 0, we just need to find if there is at least one of the same element. 

from collections import Counter

class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        map=Counter(nums)
        c=0

        if k==0:
            for key in map.keys():
                if key in map and map[key]>1:
                    c+=1
            
        else:
            for key in map.keys():
                if key+k in map:
                    c+=1

        return c



# Time Complexity :O(nlogn)
# Space Complexity :o(1)
# Did this code successfully run on Leetcode :Yes
# Any problem you faced while coding this :skipping duplicates


# Intution
#Sory to skip dups,
#two pointers

class Solution:
    def findPairs(self, nums: List[int], k: int) -> int:
        #sort
        nums.sort()
        n=len(nums)
        l, r = 0, 1
        count = 0

        while r < n:
            if l == r:
                r += 1
                continue

            val = nums[r] - nums[l]

            if val < k:
                r += 1
            elif val > k:
                l += 1
            else:
                count += 1
                left_val, right_val = nums[l], nums[r]

                while l < n and nums[l] == left_val:
                    l += 1
                while r < n and nums[r] == right_val:
                    r += 1
        return count  



        
