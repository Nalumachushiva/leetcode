# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reorderList(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: None Do not return anything, modify head in-place instead.
        """
        if not head:
            return None
        a=[]
        curr=head
        while curr:
            a.append(curr)
            curr=curr.next
        dummy=ListNode(0)
        curr=dummy
        l=0
        r=len(a)-1
        while l<r:
            a[l].next=a[r]
            l+=1
            if l==r:
                break
            a[r].next=a[l]
            r-=1
        a[l].next=None