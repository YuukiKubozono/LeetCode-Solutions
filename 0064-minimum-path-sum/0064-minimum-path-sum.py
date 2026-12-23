class Solution:
    def minPathSum(self, grid: list[list[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        
        for row in range(m):
            for col in range(n):
                if row == 0 and col == 0:
                    continue
                r = row - 1
                c = col - 1
                if 0 <= r < m and 0 <= c < n:
                    grid[row][col] += min(grid[row][c], grid[r][col])
                elif not 0 <= r < m and 0 <= c < n:
                    grid[row][col] += grid[row][c]
                else:
                    grid[row][col] += grid[r][col]
        return grid[m - 1][n - 1]
