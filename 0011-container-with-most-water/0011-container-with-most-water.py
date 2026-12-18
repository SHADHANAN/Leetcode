class Solution:
    def maxArea(self, height: List[int]) -> int:
        right=len(height)-1
        left=0
        a=0
        while left<right:
            s=right-left
            m=min(height[left],height[right])
            area=s*m
            a=max(a,area)
            if(height[left]<height[right]):
                left+=1
            else:
                right-=1
        return a
