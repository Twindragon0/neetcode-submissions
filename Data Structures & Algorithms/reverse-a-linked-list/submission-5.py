# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        self.ans = None
        def recurse(head):
            if not head.next:
                self.ans = head
                return head
            prev = recurse(head.next)
            prev.next = head
            return head
        tail = recurse(head)
        tail.next = None
        return self.ans