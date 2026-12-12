class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        map={}
        # n=len(nums)
        # for i in range(n):
        #     for j in range(i+1,n):
        #         if nums[i]+nums[j]==target:
        #             return [i,j]
        # return []


        for i, num in enumerate(nums):
            complement = target-num
            if complement in map:
                return [map[complement],i]
            map[num]=i

        return[]