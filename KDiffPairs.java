// Time Complexity : O(N)
// Space Complexity : O(N)
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this :

class Solution {
    public int findPairs(int[] nums, int k) {
        HashMap<Integer, Integer> map = new HashMap<>();
        int count = 0;
        for(int num: nums){
            map.put(num, map.getOrDefault(num, 0)+1);
        }
        for(int num: map.keySet()){
            if(k == 0){
                if(map.get(num) >= 2){
                    count++;
                }
            }
            else{
                if(map.containsKey(num+k)){
                    count++;
                }
            }
        }
        return count;
    }
}