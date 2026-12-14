class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        cur = float("-inf")
        best = float("-inf")
        def find(x):
            nonlocal cur
            nonlocal best
            cur = max(x, x + cur)
            best = max(best, cur)
        for x in nums:
            find(x)
        return best
