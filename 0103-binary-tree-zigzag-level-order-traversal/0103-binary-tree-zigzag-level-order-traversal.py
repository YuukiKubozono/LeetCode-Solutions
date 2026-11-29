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
        
        q = deque([root])
        left_to_right = True
        while q:
            row = deque()
            size = len(q)
            for i in range(size):
                node = q.popleft()
                if left_to_right:
                    row.append(node.val)
                else:
                    row.appendleft(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            ans.append(list(row))
            left_to_right = not left_to_right
        return ans
