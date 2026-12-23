class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        if obstacleGrid[0][0] == 1:
            return 0
        for r in range(m):
            for c in range(n):
                if obstacleGrid[r][c] == 1:
                    obstacleGrid[r][c] = -1
        
        obstacleGrid[0][0] = 1

        for r in range(m):
            for c in range(n):
                if r == 0 and c == 0:
                    continue
                prev_r = r - 1
                prev_c = c - 1
                if not 0 <= prev_r < m:
                    prev_r = r
                if not 0 <= prev_c < n:
                    prev_c = c
                
                if obstacleGrid[r][c] == -1:
                    obstacleGrid[r][c] = 0
                else:
                    obstacleGrid[r][c] += obstacleGrid[prev_r][c] + obstacleGrid[r][prev_c]
                
        return obstacleGrid[m - 1][n - 1]