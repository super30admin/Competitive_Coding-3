/**
 * @param {number} numRows
 * @return {number[][]}
 */
var generate = function(numRows) {
    
    let output = [];
    for(let i=0;i<numRows;i++) {
        // i= rows
        let eachRow = [];
        for(let j=0;j<=i;j++) {
            // j= number of element in the row => i+1 total elemetns per row    
            if(j===0 || j===i) {
                eachRow.push(1);
            } else {
                // consider the prvious output array element
                let sum =  output[i-1][j-1] + output[i-1][j];
                eachRow.push(sum);
            }
        }
        output.push(eachRow);
    }
    return output;
    };