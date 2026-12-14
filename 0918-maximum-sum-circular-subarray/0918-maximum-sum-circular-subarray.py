class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        cur = nums[0]
        best = nums[0]
        total = nums[0]
        best_max = nums[0]
        cur_max = nums[0]
        for i in range(1, len(nums)):
            x = nums[i]
            total += x
            cur = min(x, cur + x)
            cur_max = max(x, cur_max + x)
            best = min(best, cur)
            best_max = max(best_max, cur_max)
        if best_max < 0 :
            return best_max
        else:
            return max(best_max, total - best)