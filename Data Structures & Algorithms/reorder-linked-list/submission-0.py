# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow = head
        fast = head
        while fast.next and fast.next.next:
            fast = fast.next.next
            slow = slow.next
        slow_temp = slow.next
        slow.next = None
        slow = slow_temp

        previous = None
        while slow:
            temp = slow.next
            slow.next = previous
            previous = slow
            slow = temp
        slow = previous

        while slow:
            head_next = head.next
            slow_next = slow.next
            head.next = slow
            slow.next = head_next
            head = head_next
            slow = slow_next
        return

