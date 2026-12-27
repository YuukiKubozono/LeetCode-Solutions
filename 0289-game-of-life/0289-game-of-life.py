class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        m = len(board)
        n = len(board[0])

        dir = [(1, 0), (-1, 0), (1, 1), (1, -1), (-1, -1), (-1, 1), (0, 1), (0, -1)]
        for r in range(m):
            for c in range(n):
                count = 0
                for dr, dc in dir:
                    if not 0 <= r + dr < m:
                        continue
                    if not 0 <= c + dc < n:
                        continue
                    if board[r + dr][c + dc] == 1 or board[r + dr][c + dc] == -1:
                        count += 1
                if board[r][c] == 1 or board[r][c] == -1:
                    if count < 2 or count > 3:
                        board[r][c] = -1
                else:
                    if count == 3:
                        board[r][c] = 2
        
        for r in range(m):
            for c in range(n):
                if board[r][c] == 1 or board[r][c] == 2:
                    board[r][c] = 1
                else:
                    board[r][c] = 0                        