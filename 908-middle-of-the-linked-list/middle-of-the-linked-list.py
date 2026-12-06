
class Solution(object):
    def middleNode(self, head):
        total = 0
        temp = head

        # First traversal: Count nodes
        while temp != None:
            total += 1
            temp = temp.next

        # Find middle position
        if total % 2 == 0:
            middle = (total // 2) + 1
        else:
            middle = (total + 1) // 2

        # Second traversal
        temp = head
        i = 1

        while i <= middle:
            if i == middle:
                return temp

            temp = temp.next
            i += 1
