class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        ans = 0

        dirc = [(1, 0), (-1, 0), (0,1), (0, -1)]
        def dfs(r, c):
            if not 0 <= r < m or not 0 <= c < n:
                return
            if grid[r][c] != "1":
                return
            grid[r][c] = "#"
            for i, j in dirc:
                dfs(r + i, c + j)
        
        for r in range(m):
            for c in range(n):
                if grid[r][c] == "1":
                    dfs(r, c)
                    ans += 1
        
        return ans