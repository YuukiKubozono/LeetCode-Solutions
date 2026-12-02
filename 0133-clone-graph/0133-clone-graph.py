"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

from typing import Optional
class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        if not node:
            return
        
        self.d = {}

        def clone(old):
            if old in self.d:
                return self.d[old]
            new = Node(old.val)
            self.d[old] = new

            for nb in old.neighbors:
                new.neighbors.append(clone(nb))
            return new
        return clone(node)

