# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def postorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        l=[]
        def tree_to_list(root):
            if root is None:
                return
            tree_to_list(root.left)
            tree_to_list(root.right)
            l.append(root.val)
            return l
        if root is None:
            return l
        l=tree_to_list(root)
        return l