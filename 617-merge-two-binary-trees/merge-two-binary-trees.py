# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def mergeTrees(self, root1, root2):
        """
        :type root1: Optional[TreeNode]
        :type root2: Optional[TreeNode]
        :rtype: Optional[TreeNode]
        """
        if root1 is None and root2 is None:
            return None
        elif root1 is None:
            return root2
        elif root2 is None:
            return root1
        l_m=self.mergeTrees(root1.left, root2.left)
        r_m=self.mergeTrees(root1.right, root2.right)
        root1.val=root1.val+root2.val
        root1.left=l_m
        root1.right=r_m
        return root1   