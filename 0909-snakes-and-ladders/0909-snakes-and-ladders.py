from collections import deque
class Solution:
    def snakesAndLadders(self, board: list[list[int]]) -> int:
        n = len(board)
        
        r = 0
        c = 0

        def step(i):
            id = i - 1
            row = id // n
            r = n - 1 - row

            if row % 2 == 1:
                c = n - 1 - id % n
            else:
                c = id % n
            return r, c
        
        q = deque([(1, 0)])
        seen = {1}
        while q:
            square, times = q.popleft()
            for dice in range(1, 7):
                nxt = square + dice
                if nxt > n ** 2:
                    break
                r, c = step(nxt)
                if board[r][c] != -1:
                    nxt = board[r][c]
                if nxt == n ** 2:
                    return times + 1
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, times + 1))
        return -1
            