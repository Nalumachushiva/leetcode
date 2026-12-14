# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def minDepth(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: int
        """
        if root is None:
            return 0
        q=deque([root])
        d=0
        while q:
            n=len(q)
            d+=1
            for i in range(n):
                curr=q.popleft()
                if not curr.left and not curr.right:
                    return d
                if curr.left:
                    q.append(curr.left)
                if curr.right:
                    q.append(curr.right)
        return d