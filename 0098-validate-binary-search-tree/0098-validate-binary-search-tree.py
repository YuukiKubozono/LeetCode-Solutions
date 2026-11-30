# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        low = float('-inf')
        hight = float('inf')

        def valid(node, low, hight):
            if not node:
                return True

            left_ok = valid(node.left, low, node.val)
            right_ok = valid(node.right, node.val, hight)

            if low < node.val < hight:
                return left_ok and right_ok
            else:
                return False
        return valid(root, low, hight)