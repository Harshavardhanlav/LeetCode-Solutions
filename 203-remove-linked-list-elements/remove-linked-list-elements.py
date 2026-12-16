# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeElements(self, head: ListNode | None, val: int) -> ListNode | None:
        i = head
        if i == None:
            return None
        j = head.next
        while j!= None:
            if j.val == val:
                i.next = j.next
                j = j.next
            else:
                i = i.next
                j = j.next
        if head.val == val:
            head = head.next
        return head