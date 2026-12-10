# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseKGroup(self, head, k):
        """
        :type head: Optional[ListNode]
        :type k: int
        :rtype: Optional[ListNode]
        """
        if not head or k==1:
            return head
        dummy = ListNode(0)
        dummy.next = head
        prev = dummy

        while True:
            curr = prev.next
            end = prev

            for i in range(k):
                end = end.next
                if not end:
                    return dummy.next

            next_group = end.next

            p = next_group
            curr = prev.next

            for i in range(k):
                temp = curr.next
                curr.next = p
                p = curr
                curr = temp

            temp = prev.next
            prev.next = end
            prev = temp

        return dummy.next