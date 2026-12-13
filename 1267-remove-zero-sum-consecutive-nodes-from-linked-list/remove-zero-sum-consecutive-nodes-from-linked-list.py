# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def removeZeroSumSublists(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        curr=head
        num=[]
        while curr:
            num.append(curr.val)
            curr=curr.next
        i=0
        while i<len(num):
            total=0
            found=False
            for j in range(i,len(num)):
                total+=num[j]
                if total==0:
                    del num[i:j+1]
                    i=0
                    found=True
                    break
            if not found:
                i+=1
        dummy=ListNode(0)
        curr=dummy
        for i in num:
            curr.next=ListNode(i)
            curr=curr.next
        return dummy.next