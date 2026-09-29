# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = 0
        curr = head
        while curr:
            length += 1
            curr = curr.next

        idx = length-n
        if idx == 0:
            return head.next
        
        curr = head
        skip = curr.next.next
        i = 1
        while i != idx:
            curr = curr.next
            skip = skip.next
            i += 1
        curr.next = skip
        return head
