class Solution {
    public List<List<Integer>> threeSum(int[] nums) {
     List<List<Integer>>res=new ArrayList<>();
    Arrays.sort(nums);
    
    for(int i=0;i<nums.length;i++){
        int left=i+1;
        int right=nums.length-1;

        if(i>0 && nums[i]==nums[i-1]){
            continue;
        }
        while(left<right){
            int total = nums[i]+nums[left]+nums[right];

            if(total<0){
                left+=1;
            }
            else if(total>0){
                right-=1;
            }
            else{
               res.add(Arrays.asList(nums[i],nums[left],nums[right]));
                left+=1;
                right-=1;

                while(left<right && nums[left]==nums[left-1]){
                    left+=1;
                }
                while(left<right && nums[right]==nums[right+1]){
                    right-=1;
                }
            
            }
        }

    }
    return res;
    }
}