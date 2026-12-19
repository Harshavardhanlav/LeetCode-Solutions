# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findBottomLeftValue(self, root: TreeNode | None) -> int:
        dic = {}
        def solve(root, level):
            if root == None:
                return None
            
            if level not in dic:
                dic[level] = root.val
            
            solve(root.left, level+1)
            solve(root.right, level+1)
        solve(root, 0)
        _, a = dic.popitem()
        return a