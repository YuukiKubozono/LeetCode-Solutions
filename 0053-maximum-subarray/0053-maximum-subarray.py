class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur = nums[0]
        best = nums[0]
        for i in range(1, len(nums)):
            x = nums[i]
            cur = max(x, x + cur)
            best = max(best, cur)
        return best
