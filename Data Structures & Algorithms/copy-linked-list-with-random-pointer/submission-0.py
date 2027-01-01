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
        Cpy={None:None}
        curr=head
        while curr:
            copy=Node(curr.val)
            Cpy[curr]=copy
            curr=curr.next
        curr=head
        while curr:
            copy=Cpy[curr]
            copy.next=Cpy[curr.next]
            copy.random=Cpy[curr.random]
            curr=curr.next
        return Cpy[head]