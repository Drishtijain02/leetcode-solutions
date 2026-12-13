# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        if head.next==None:
            return None
        slow=head
        fast=head
        while(fast.next.next!=None and fast.next.next.next!=None):
            slow=slow.next
            fast=fast.next.next
        dell=slow.next
        slow.next=slow.next.next
        del dell
        return head
        
        