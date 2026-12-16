class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        maxarea=0
        n=len(height)
        left=0
        right=n-1
        while left<right:
            width=right-left
            h=min(height[left],height[right])
            area=width*h
            maxarea=max(maxarea,area)

            if height[left]<height[right]:
                left+=1
            else:
                right-=1
        return maxarea