class Solution:
    def maximumSubarraySum(self, nums: list[int], k: int) -> int:
        n=len(nums)
        currsum=0
        maxsum=0
        map={}
        for i in range(k):
            currsum+=nums[i]
            map[nums[i]]=map.get(nums[i],0)+1
        if len(map)==k:
            maxsum=currsum
        
        for right in range(k,n):
            currsum+=nums[right]
            map[nums[right]]=map.get(nums[right],0)+1

            currsum-=nums[right-k]
            map[nums[right-k]]-=1
            if map[nums[right-k]]==0:
                del map[nums[right-k]]
            if len(map)==k:
                maxsum=max(maxsum,currsum)
        return maxsum
