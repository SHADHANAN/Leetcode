class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k%=len(nums)
        # print(k)
        nums[:]=nums[-k:]+nums[:-k]
        return nums
        