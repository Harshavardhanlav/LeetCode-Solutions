# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        l3 = None
        tailNode = None
        carry = 0
        while l1 != None or l2!= None:
            if l1 == None:
                val1 = 0
            else:
                val1 = l1.val
            if l2 == None:
                val2 = 0
            else:
                val2 = l2.val
            sum_i = val1 + val2 + carry
            print(val1,val2,end = " ")
            print(sum_i)
            if len(str(sum_i)) > 1:
                print("entered")
                newNode = ListNode((sum_i % 10))
                carry = sum_i // 10
                print(carry)
            else:
                print(carry)
                newNode = ListNode(sum_i)
                carry = 0
            if l3 == None:
                l3 = newNode
                tailNode = newNode
            else:
                tailNode.next = newNode
                tailNode = newNode
            if l1 != None:
                l1 = l1.next
            if l2 != None:
                l2 = l2.next
        if carry != 0:
            tailNode.next = ListNode(carry)
        return l3
        