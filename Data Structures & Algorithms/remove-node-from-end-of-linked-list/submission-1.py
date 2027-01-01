# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        curr,k=head,0
        while curr:
            curr=curr.next
            k+=1
        curr=head
        for i in range(k+1-n):
            if i==(k-n-1):
                prev=curr
            if (k-n-1)<0:
                prev=curr.next
            curr=curr.next
        if k==n:
            return prev
        else:
            prev.next=curr
            return head