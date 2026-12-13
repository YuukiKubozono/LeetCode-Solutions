"""
# Definition for a QuadTree node.
class Node:
    def __init__(self, val, isLeaf, topLeft, topRight, bottomLeft, bottomRight):
        self.val = val
        self.isLeaf = isLeaf
        self.topLeft = topLeft
        self.topRight = topRight
        self.bottomLeft = bottomLeft
        self.bottomRight = bottomRight
"""

class Solution:
    def construct(self, grid: List[List[int]]) -> 'Node':
        n = len(grid)
        def dfs(row, col, width):
            judge = grid[row][col]
            same = True
            for r in range(width):
                for c in range(width):
                    if judge != grid[row + r][col + c]:
                        same = False
            if same:
                return Node(judge == 1, True, None, None, None, None)
            width = width // 2
            topLeft = dfs(row, col, width)
            topRight = dfs(row, col + width, width)
            bottomLeft = dfs(row + width, col, width)
            bottomRight = dfs(row + width, col + width, width)
            return Node(True, False, topLeft, topRight, bottomLeft, bottomRight)
        return dfs(0, 0, n)