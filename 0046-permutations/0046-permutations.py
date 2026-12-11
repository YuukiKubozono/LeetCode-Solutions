class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans = []
        path = []
        used = set()

        def dfs():
            if len(path) == len(nums):
                ans.append(path.copy())
                return
            for ch in nums:
                if ch in used:
                    continue
                path.append(ch)
                used.add(ch)
                dfs()
                path.pop()
                used.remove(ch)
        dfs()
        return ans