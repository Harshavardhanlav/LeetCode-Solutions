
class Solution(object):
    def mergeTwoLists(self, list1, list2):

        head = None
        tail = None

        while list1 is not None and list2 is not None:

            if list1.val <= list2.val:
                new_node = ListNode(list1.val)
                list1 = list1.next
            else:
                new_node = ListNode(list2.val)
                list2 = list2.next

            if head is None:
                head = new_node
                tail = new_node
            else:
                tail.next = new_node
                tail = new_node

        while list1 is not None:
            new_node = ListNode(list1.val)

            if head is None:
                head = new_node
                tail = new_node
            else:
                tail.next = new_node
                tail = new_node

            list1 = list1.next

        while list2 is not None:
            new_node = ListNode(list2.val)

            if head is None:
                head = new_node
                tail = new_node
            else:
                tail.next = new_node
                tail = new_node

            list2 = list2.next

        return head
