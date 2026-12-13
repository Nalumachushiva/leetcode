# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeNodes(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr=head
        num=[]
        count=0
        while curr:
            num.append(curr.val)
            curr=curr.next
        result=[]
        maxi=float('-inf')
        for i in range(len(num)-1, -1, -1):
            if num[i]>=maxi:
                result.append(num[i])
                maxi=num[i]
        dummy=ListNode(0)
        curr=dummy
        result.reverse()
        for i in result:
            curr.next=ListNode(i)
            curr=curr.next
        return dummy.next