# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def rotateRight(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if not head or not head.next:
            return head

        curr=head
        l=0
        while curr:
            l+=1
            curr=curr.next
        k=k%l
        for i in range(k):
            curr=head
            prev=None
            while curr.next:
                prev=curr
                curr=curr.next
            prev.next=None
            curr.next=head
            head=curr
        return head