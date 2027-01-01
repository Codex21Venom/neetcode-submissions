# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        h={}
        dummy=ListNode()
        curr,k=head,0
        while curr:
            h[k]=curr
            k=k+1
            curr=curr.next
        tail=dummy
        left, right = 0, k - 1
        while left < right:
            tail.next = h[left]
            tail.next.next = h[right]
            tail = tail.next.next
            left += 1
            right -= 1
        if left == right:       # Odd length: attach the leftover middle node
            tail.next = h[left]
            tail = tail.next

        tail.next = None