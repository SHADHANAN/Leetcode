class Solution:
    def threeSumClosest(self, nums: list[int], target: int) -> int:
      nums.sort()
      i=0
      cl=nums[0]+nums[1]+nums[2]
      while i<len(nums)-2:
        left=i+1
        right=len(nums)-1
        while left<right:
            tot=nums[i]+nums[left]+nums[right]
            if(abs(tot-target)<abs(cl-target)):
                cl=tot
            if(target==tot):
                return tot
            elif target>tot:
                left+=1
            else:
                right-=1
        i+=1
      return cl