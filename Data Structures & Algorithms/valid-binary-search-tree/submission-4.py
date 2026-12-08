# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        l=[]
        def tree_to_list(root):
            if not root:
                return
            tree_to_list(root.left)
            l.append(root.val)
            tree_to_list(root.right)
            return l
        l=tree_to_list(root)
        for i in range(1,len(l)):
            if l[i-1] >= l[i]:
                return False
        return True