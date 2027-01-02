# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def isPalindrome(self, head: ListNode | None) -> bool:
        i = 0
        def solve(h, j):
            nonlocal i, head
            if h == None:
                return True
            ans = solve(h.next, j+1)
            if i >= j:
                return ans
            i+=1
            if ans == False:
                return ans
            if h.val == head.val:
                head = head.next
                return True
            else:
                h = h.next
                return False
        return solve(head,0)