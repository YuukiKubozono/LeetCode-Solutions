class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])

        dp = []
        for _ in range(m):
            dp.append([0] * n)
        
        dp[0][0] = 1

        for r in range(m):
            for c in range(n):
                if obstacleGrid[r][c] == 0:
                    if r == 0 and c == 0:
                        continue
                    elif 0 == r:
                        dp[r][c] = dp[r][c - 1]
                    elif c == 0:
                        dp[r][c] = dp[r - 1][c]
                    else:
                        dp[r][c] = dp[r - 1][c] + dp[r][c - 1]
                else:
                    dp[r][c] = 0
        return dp[m - 1][n - 1]
        