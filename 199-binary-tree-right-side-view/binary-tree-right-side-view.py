# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        dic = {}
        def solve(root, level):
            if root == None:
                return None
            
            if level not in dic:
                dic[level] = root.val

            solve(root.right, level+1)
            solve(root.left, level+1)
        solve(root, 0)
        list1 = []
        for i in dic:
            list1.append(dic[i])

        return list1