# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if len(lists) == 0:
            return None
        if len(lists) == 1:
            return lists[0]
        current = lists
        while len(current) > 1: 
            mergedLists = []
            while len(current) > 1:
                head1 = current.pop()
                head2 = current.pop()
                dummy = node = ListNode()
                while head1 and head2:
                    if head1.val < head2.val:
                        node.next = head1
                        head1 = head1.next
                    else:
                        node.next = head2
                        head2 = head2.next
                    node = node.next
                if head2:
                    node.next = head2
                if head1:
                    node.next = head1
                
                mergedLists.append(dummy.next)
            current += mergedLists
            
        return current[0]
        

