class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])
        dirc = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        store = set()

        def dfs(r, c):
            if not 0 <= r < m or not 0 <= c < n:
                return
            if (r, c) in store:
                return

            if board[r][c] != "O":
                return
            store.add((r, c))
            for (i, j) in dirc:
                dfs(r + i, c + j)
        
        for i in range(m):
            dfs(i, 0)
            dfs(i, n - 1)
        for j in range(n):
            dfs(0, j)
            dfs(m - 1, j)

        for r in range(m):
            for c in range(n):
                if (r, c) not in store:
                    board[r][c] = "X"
        