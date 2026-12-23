class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        leftsum=[0]
        l=0
        rightsum=[0]
        r=0
        for i in nums:
            if(l<len(nums)-1):
                leftsum.append(leftsum[l]+i)
                l+=1
        for i in range(len(nums)-1,-1,-1):
            if(r<len(nums)-1):
                rightsum.append(rightsum[r]+nums[i])
                r+=1
        rightsum.sort(reverse=True)
        su=[]
        for i in range(len(nums)):
            su.append(abs(rightsum[i]-leftsum[i]))
        return su