class Solution:
    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
        n=len(nums)
        left=0
        pro=1
        cnt=0
        if k<=1:
            return 0
        
        for right in range(n):
            pro*=nums[right]

            while pro>=k:
                pro//=nums[left]
                left+=1
            cnt+=right-left+1
        return cnt
            