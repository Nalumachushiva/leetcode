# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def oddEvenList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr=head
        num1=[]
        num2=[]
        count=0
        while curr:
            if count%2==0:
                num1.append(curr.val)
                count+=1
            else:
                num2.append(curr.val)
                count+=1
            curr=curr.next
        num=num1+num2
        dummy=ListNode(0)
        curr=dummy
        for i in num:
            curr.next=ListNode(i)
            curr=curr.next
        return dummy.next