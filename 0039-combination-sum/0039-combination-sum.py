class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans = []
        path = []
        total = 0
        n = len(candidates)
        
        def dfs(start):
            nonlocal total
            if total == target:
                ans.append(path.copy())
                return
            elif total > target:
                return
            for i in range(start, n):
                path.append(candidates[i])
                total += candidates[i]
                dfs(i)
                path.pop()
                total -= candidates[i]
        dfs(0)
        return ans
