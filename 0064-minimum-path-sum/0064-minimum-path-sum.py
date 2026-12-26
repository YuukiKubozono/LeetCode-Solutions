class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])

        dp = []
        for _ in range(m):
            dp.append([0] * n)
        
        dp[0][0] = grid[0][0]

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue
                elif 0 == r:
                    dp[r][c] = grid[r][c] + dp[r][c - 1]
                elif c == 0:
                    dp[r][c] = grid[r][c] + dp[r - 1][c]
                else:
                    dp[r][c] = grid[r][c] + min(dp[r - 1][c], dp[r][c - 1])
        
        return dp[r][c]