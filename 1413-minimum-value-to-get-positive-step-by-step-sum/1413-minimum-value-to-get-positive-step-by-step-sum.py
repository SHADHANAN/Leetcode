class Solution:
    def minStartValue(self, nums: list[int]) -> int:
        prefixsum=[0]
        c=0
        for i in nums:
            prefixsum.append(prefixsum[c]+i)
            c+=1
        return 1-min(prefixsum)