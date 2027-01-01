# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: ListNode | None) -> ListNode | None:
        if head == None:
            return
        def solve(h, curr):
            if h.next == None:
                return h
            if curr.next == None:
                h.next = None
                curr.next = h
                return curr
            n = solve(curr.next, curr.next.next)
            curr.next = h
            h.next = n
            return curr
        return solve(head, head.next)
        