# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        """
        Do not return anything, modify head in-place instead.
        """

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reorderList(self, head: ListNode) -> None:
        if not head or not head.next:
            return

        slow, fast = head, head
        prev = None
        
        while fast and fast.next:
            prev = slow
            slow = slow.next
            fast = fast.next.next

        if prev:
            prev.next = None
        
        head1 = head
        head2 = slow

        head2 = self._reverseList(head2)

        self._mergeLists(head1, head2)


    def _reverseList(self, head: ListNode) -> ListNode:
        prev = None
        current = head
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        return prev


    def _mergeLists(self, l1: ListNode, l2: ListNode) -> None:
        while l1 and l2:
            l1_next = l1.next
            l2_next = l2.next
            
            l1.next = l2
            
            if l1_next:
                l2.next = l1_next
            
            l1 = l1_next
            l2 = l2_next  