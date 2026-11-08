class Solution {
    public int hammingWeight(int n) {
       int cnt=0;
       while(n!=0){
        n=n&(n-1);
        cnt++; 
       } 
       return cnt;
    }
}


// public class Solution {
//     public int hammingWeight(int n) {
//         int res = 0;
//         for (int i = 0; i < 32; i++) {
//             if (((n >> i) & 1) == 1) {
//                 res += 1;
//             }
//         }
//         return res;        
//     }
// }