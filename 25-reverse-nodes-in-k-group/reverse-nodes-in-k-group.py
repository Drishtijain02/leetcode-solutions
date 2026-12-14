# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: ListNode | None, k: int) -> ListNode | None:
        def getKthnode(temp,k):
            while(temp!=None and k>1):
                k=k-1
                temp=temp.next
            return temp
        def reverse(temp):
            prev=None
            while(temp!=None):
                front=temp.next
                temp.next=prev
                prev=temp
                temp=front
            return prev
        temp=head
        while(temp!=None):
            kthNode=getKthnode(temp,k)
            if (kthNode==None):
                if(prevNode):
                    prevNode.next=temp
                    break
            nextNode=kthNode.next
            kthNode.next=None
            reverse(temp)
            if(temp==head):
                head=kthNode
            else:
                prevNode.next=kthNode
            prevNode=temp
            temp=nextNode
        return head
        
        
            
        