# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def zigzagLevelOrder(self, root: TreeNode | None) -> list[list[int]]:
        ans = []

        if not root:
            return ans
        level = 0
        q = deque([root])

        while q:
            ans.append([])
            size = len(q)
            for i in range(size):
                node = q.popleft()
                ans[level].append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            if level % 2 == 1:
                ans[level].reverse()
            level += 1
        return ans
            