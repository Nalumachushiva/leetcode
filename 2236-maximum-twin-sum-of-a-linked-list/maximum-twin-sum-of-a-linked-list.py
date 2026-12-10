# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def pairSum(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: int
        """
        curr=head
        l=0
        num=[]
        while curr:
            num.append(curr.val)
            curr=curr.next
            l+=1
        count=0
        i=0
        j=l-1
        for i in range(j):
            count=max(count,num[i]+num[j])
            i+=1
            j-=1
        return count
        