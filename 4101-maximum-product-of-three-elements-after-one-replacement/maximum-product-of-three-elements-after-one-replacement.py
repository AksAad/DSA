class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums = [abs(x) for x in nums]
        nums.sort()
        nums[0] = 10**5
        nums.sort()
        return nums[-1] * nums[-2] * nums[-3]