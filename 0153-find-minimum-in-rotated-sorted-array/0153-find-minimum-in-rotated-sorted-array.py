class Solution:
    def findMin(self, nums: list[int]) -> int:
        n = len(nums)
        if nums[0] < nums[n - 1]:
            return nums[0]
        left = 0
        right = n - 1

        while left < right:
            mid = (left + right) // 2
            if nums[right] < nums[mid]:
                left = mid + 1
            else:
                right = mid
        return nums[left]

            