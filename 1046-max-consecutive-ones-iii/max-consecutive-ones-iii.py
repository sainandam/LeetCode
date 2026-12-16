class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        n=len(nums)
        maxl=0
        left=0
        zcnt=0
        for right in range(n):
            if nums[right]==0:
                zcnt+=1
            
            while zcnt>k:
                if nums[left]==0:
                    zcnt-=1
                
                left+=1
            maxl=max(maxl,right-left+1)
        return maxl