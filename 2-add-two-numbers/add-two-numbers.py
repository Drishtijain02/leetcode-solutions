# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy=ListNode(0)
        curr=dummy
        t1=l1
        t2=l2
        carry=0
        while(t1 or t2 or carry):
            summ=carry
            if t1:
                summ+=t1.val
                t1=t1.next
            if t2:
                summ+=t2.val
                t2=t2.next
            carry=summ//10
            digit=summ%10
            curr.next=ListNode(digit)
            curr=curr.next
        return dummy.next
        