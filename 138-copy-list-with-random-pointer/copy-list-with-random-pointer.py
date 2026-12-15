"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        temp=head
        hashh={}
        while(temp!=None):
            newnode=Node(temp.val)
            hashh[temp]=newnode
            temp=temp.next
        temp=head
        while(temp!=None):
            copyNode=hashh[temp]
            copyNode.next = hashh.get(temp.next)
            copyNode.random = hashh.get(temp.random)
            temp=temp.next
        return hashh.get(head)
        