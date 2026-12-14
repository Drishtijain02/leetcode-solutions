
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head is None or head.next is None:
            return head

        temp = head
        leng = 1
        while temp.next is not None:
            leng += 1
            temp = temp.next
        k=k%leng
        if k == 0:
            return head
        temp.next = head
        newTail = head
        for i in range(leng-k-1):
            newTail = newTail.next
        newHead = newTail.next
        newTail.next = None
        return newHead
