# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def deleteMiddle(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr=head
        l=0
        num=[]
        while curr:
            num.append(curr.val)
            curr=curr.next
            l+=1
        num.pop(l//2)
        dummy=ListNode(0)
        curr=dummy
        for x in num:
            curr.next=ListNode(x)
            curr=curr.next
        return dummy.next