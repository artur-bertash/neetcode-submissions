# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        def findMin(root):
            while root.left:
                root = root.left
            return root
        if not root:
            return
        if root.val == key:
            if not root.left:
                return root.right
            if not root.right:
                return root.left
            
            successor = findMin(root.right)
            root.val = successor.val
            root.right = self.deleteNode(root.right, successor.val)
        
        if root.val < key:
            root.right = self.deleteNode(root.right, key)
        else:
            root.left = self.deleteNode(root.left, key)
        return root