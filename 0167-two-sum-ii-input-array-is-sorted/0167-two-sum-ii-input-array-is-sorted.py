class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        left=0
        right=len(numbers)-1
        while left<right:
            tot=numbers[left]+numbers[right]
            if(tot==target):
                return left+1,right+1
            elif tot<target:
                left+=1
            else:
                right-=1
        