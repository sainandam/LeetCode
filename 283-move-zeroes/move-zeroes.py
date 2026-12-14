class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        j=0
        n=len(nums)
        for i in range(n):
            if nums[i]!=0:
                if i!=j:
                    nums[j]=nums[i]
                    nums[i]=0
                j+=1