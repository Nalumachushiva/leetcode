# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def isBalanced(self, root):
        """
        :type root: Optional[TreeNode]
        :rtype: bool
        """
        if not root:
            return True
        def height(node):
            if not node:
                return 0
            q=deque([node])
            d=0
            while q:
                n = len(q)
                d += 1
                for i in range(n):
                    curr=q.popleft()
                    if curr.left:
                        q.append(curr.left)
                    if curr.right:
                        q.append(curr.right)
            return d
        q=deque([root])
        while q:
            curr=q.popleft()
            ld=height(curr.left)
            rd=height(curr.right)
            if abs(ld - rd) > 1:
                    return False
            if curr.left:
                q.append(curr.left)
            if curr.right:
                q.append(curr.right)
        return True