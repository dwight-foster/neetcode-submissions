# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head or not head.next:
            return None
        node = first = ListNode(0, next=head)
        second = head
        counter = n
        while second:
            second = second.next
            counter -= 1
            if counter < 0:
                first = first.next
        
        first.next = first.next.next if first.next else None
        return node.next