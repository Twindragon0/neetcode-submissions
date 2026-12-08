# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        def recurse(head):
            if not head:
                return 0
            val = recurse(head.next) + 1
            if val == n+1:
                head.next = head.next.next
            return val
        res = recurse(head)
        if res == n:
            return head.next
        return head
