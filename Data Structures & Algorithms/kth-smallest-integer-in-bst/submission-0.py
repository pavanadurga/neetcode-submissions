# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        l=[]
        def tree_to_list(root):
            if not root:
                return
            tree_to_list(root.left)
            l.append(root.val)
            tree_to_list(root.right)
            return l
        l=tree_to_list(root)
        return l[k-1]