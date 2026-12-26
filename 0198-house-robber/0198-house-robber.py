class Solution:
    def rob(self, nums: list[int]) -> int:
        n = len(nums)
        dp = [0] * n
        dp[0] = nums[0]
        for i in range(1, n):
            if i == 1:
                dp[1] = max(nums[1], nums[0])
            else:
                dp[i] = max(dp[i - 1], dp[i - 2] + nums[i])
        return max(dp)