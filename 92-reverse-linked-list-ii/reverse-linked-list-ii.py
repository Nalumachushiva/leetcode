# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        if not head.next:
            return head
        curr=head
        a=[]
        while curr:
            a.append(curr.val)
            curr=curr.next
        dummy=ListNode(0)
        curr=dummy
        a[left-1:right]=a[left-1:right][::-1]
        for i in range(len(a)):
            curr.next=ListNode(a[i])
            curr=curr.next
        return dummy.next