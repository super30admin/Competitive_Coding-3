// Time Complexity : O(n^2)
// Space Complexity : O(1) 
// Did this code successfully run on Leetcode : Yes
// Any problem you faced while coding this :

class Solution {
    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> result = new ArrayList<>();

        for (int i = 1; i <= numRows; i++) {
            List<Integer> currentRow = new ArrayList<>();
            int val = 1;
            currentRow.add(val);

            for (int k = 1; k < i; k++) {
                val = val * (i - k) / k;
                currentRow.add(val);
            }

            result.add(currentRow);
        }

        return result;
    }
}