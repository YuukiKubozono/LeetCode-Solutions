import heapq
class Solution:
    def kSmallestPairs(self, nums1: list[int], nums2: list[int], k: int) -> list[list[int]]:
        heap = []
        for r in range(min(k, len(nums1))):
            heapq.heappush(heap, (nums1[r] + nums2[0], r, 0))

        ans = []
        while len(ans) < k:
            total, r, c = heapq.heappop(heap)
            ans.append([nums1[r], nums2[c]])
            if c + 1 < len(nums2):
                heapq.heappush(heap, (nums1[r] + nums2[c + 1], r, c + 1))
        return ans