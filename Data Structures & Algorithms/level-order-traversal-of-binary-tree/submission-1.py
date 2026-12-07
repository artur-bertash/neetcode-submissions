# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        res = []
        q = deque()
        q.append(root) if root else None
        while q:
            level_length = len(q)
            level_res = []
            while level_length:
                cur = q.popleft()
                level_res.append(cur.val)
                level_length-=1
                q.append(cur.left) if cur.left else None
                q.append(cur.right) if cur.right else None
            res.append(level_res)
        return res
