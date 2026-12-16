class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix=[]
        sums=0
        for i in nums:
            sums+=i
            prefix.append(sums)
        return prefix
        