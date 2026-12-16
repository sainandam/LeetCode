class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        
        # for i in range(n):
        #     pro=1
        #     for j in range(i,n):
        #         pro*=nums[j]
        #         if pro<k:
        #             cnt+=1
        #         else:
        #             break
        # return cnt
        if k<=1:
            return 0
        
        cnt=0
        n=len(nums)
        left=0
        pro=1
        for right in range(n):
            pro*=nums[right]

            while pro>=k:
                pro//=nums[left]
                left+=1     
            cnt+=right-left+1
        return cnt
