# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        if head.next==None:
            return True
        slow=head
        fast=head
        while(fast.next!=None and fast.next.next!=None):
            slow=slow.next
            fast=fast.next.next
        temp=slow.next
        prev=None
        while(temp!=None):
            front=temp.next
            temp.next=prev
            prev=temp
            temp=front
        first=head
        second=prev
        while(second!=None):
            if first.val!=second.val:
                return False
            first=first.next
            second=second.next
        return True
        