// Time Complexity : O(n^2)
// Space Complexity : O(n^2) including output, O(1) auxiliary space.
// Did this code successfully run on Leetcode : Yes.
// Any problem you faced while coding this : No 
//Approach: Generate each row of Pascal's Triangle using the previously generated row. Set the first and last elements of every row to 1, and calculate each intermediate element by adding the two adjacent elements from the previous row. Add each completed row to the result list and return it after generating all the rows.
class Solution {
    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> res = new ArrayList<>();
        if(numRows == 1){
            List<Integer> r = new ArrayList<>();
            r.add(1);
            res.add(r);       
            return res;                      

        }
        for(int i=0;i<numRows;i++){
             List<Integer> temp = new ArrayList<>();
            temp.add(1);
            for(int j=1;j<i;j++){
                int t = res.get(i-1).get(j) + (res.get(i-1).get(j-1));
                temp.add(t);

            }
            if(i >0 ){
                temp.add(1);
            }
            res.add(temp);

        }

        return res;
        
    }
}
