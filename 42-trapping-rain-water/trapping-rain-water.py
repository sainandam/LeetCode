class Solution(object):
    def trap(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        # total=0
        # for i in range(len(height)):
        #     leftmax=max(height[:i+1])
        #     rightmax=max(height[i:])
        #     water=min(leftmax,rightmax)-height[i]
        #     total+=water
        # return total
        left=0
        right=len(height)-1
        leftmax=0
        rightmax=0
        total_water=0
        while left<right:
            if height[left]<height[right]:
                if height[left]>leftmax:
                    leftmax=height[left]
                else:
                    total_water+=leftmax-height[left]
                left+=1
            else:
                if height[right]>rightmax:
                    rightmax=height[right]
                else:
                    total_water+=rightmax-height[right]
                right-=1
        return total_water