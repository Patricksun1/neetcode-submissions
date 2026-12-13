# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if root is None:
            return False
        if subRoot is None:
            return False
        if self.checkSame(root, subRoot):
            return True

        return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)
       



    def checkSame(self, root1, root2):
        if root1 is None and root2 is None:
            return True
        if root1 is None and root2 is not None or root1 is not None and root2 is None:
            return False

        if root1.val is not root2.val:
            return False
        return self.checkSame(root1.left, root2.left) and self.checkSame(root1.right, root2.right) 


