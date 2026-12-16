class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        cnt=0
        n=len(nums)
        maxl=0
        # for i in range(n):
        #     if nums[i]==1:
        #         cnt+=1
        #     else:
        #         cnt=0
        #     maxl=max(maxl,cnt)
        # return maxl
        left=0
        for right in range(n):
            if nums[right]==0:
                left=right+1
            else:
                maxl=max(maxl,right-left+1)
        return maxl