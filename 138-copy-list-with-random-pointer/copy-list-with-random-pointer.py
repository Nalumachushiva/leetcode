"""
# Definition for a Node.
class Node:
    def __init__(self, x, next=None, random=None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution(object):
    def copyRandomList(self, head):
        """
        :type head: Node
        :rtype: Node
        """
        if not head:
            return None
        curr=head
        a=[]
        while curr:
            a.append(curr)
            curr=curr.next
        dummy=Node(0)
        curr=dummy
        b=[]
        for i in range(len(a)):
            new=Node(a[i].val)
            b.append(new)
            curr.next=new
            curr=curr.next
        for i in range(len(a)):
            if a[i].random:
                b[i].random=b[a.index(a[i].random)]
        return dummy.next