# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def insertGreatestCommonDivisors(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr=head
        while curr and curr.next:
            a=curr.val
            b=curr.next.val
            while b:
                a,b=b,a%b
            new=ListNode(a)
            new.next=curr.next
            curr.next=new
            curr=new.next
        return head