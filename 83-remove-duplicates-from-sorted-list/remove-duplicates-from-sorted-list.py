# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteDuplicates(self, head: ListNode | None) -> ListNode | None:
        i = head
        if head == None:
            return None
        if head.next == None:
            return head
        j = head.next
        while j!= None:
            if i.val == j.val:
                i.next = j.next
                j = j.next
            else:
                i = i.next
                j = j.next
        return head