# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def partition(self, head, x):
        """
        :type head: Optional[ListNode]
        :type x: int
        :rtype: Optional[ListNode]
        """
        curr=head
        num1=[]
        num2=[]
        while curr:
            if curr.val>=x:
                num2.append(curr.val)
            else:
                num1.append(curr.val)
            curr=curr.next
        num=num1+num2
        dummy=ListNode(0)
        curr=dummy
        for i in num:
            curr.next=ListNode(i)
            curr=curr.next
        return dummy.next
