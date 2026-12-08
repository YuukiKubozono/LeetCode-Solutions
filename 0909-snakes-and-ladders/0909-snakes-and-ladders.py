from collections import deque
class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        goal = n * n

        def get_rc(square):
            idx = square - 1
            row_from_bottom = idx // n
            c = idx % n
            if row_from_bottom % 2 == 1:
                c = n - 1 - c
            r = n - 1 - row_from_bottom
            return r, c
        
        q = deque([(1, 0)])
        seen = {1}
        while q:
            square, moves = q.popleft()
            for dice in range(1, 7):
                nxt = square + dice
                if nxt > goal:
                    break
                r, c = get_rc(nxt)
                if board[r][c] != -1:
                    nxt = board[r][c]
                if nxt == goal:
                    return moves + 1
                if nxt in seen:
                    continue
                seen.add(nxt)
                q.append((nxt, moves + 1))
        return -1