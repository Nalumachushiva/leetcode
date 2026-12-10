# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution(object):
    def detectCycle(self, head):
        """
        :type head: ListNode
        :rtype: ListNode
        """
        a=set()
        curr=head
        while curr:
            if curr in a:
                return curr
            a.add(curr)
            curr=curr.next
        return None  