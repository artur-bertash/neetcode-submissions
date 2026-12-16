# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        st = collections.deque([root])
        res = []
        while st:
            l = len(st)

            while l:
                last = st.popleft()
                if last.left:
                    st.append(last.left)
                if last.right:
                    st.append(last.right)
                l -=1
                
            res.append(last.val)
        return res

        