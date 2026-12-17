class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        l=0
        r=1
        while(r<len(nums)):
            if(nums[l]==nums[r]):
                nums.remove(nums[r])
            else:
                l=l+1
                r=r+1
        print(nums)
    