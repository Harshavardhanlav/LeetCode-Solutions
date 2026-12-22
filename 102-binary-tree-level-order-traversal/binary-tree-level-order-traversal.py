class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        res = []
        if not root:
            return res

        queue = [root, None]
        level = []

        while queue:
            curr = queue.pop(0)

            if curr is None:
                res.append(level)
                level = []

                if queue:
                    queue.append(None)

                continue

            level.append(curr.val)

            if curr.left:
                queue.append(curr.left)

            if curr.right:
                queue.append(curr.right)

        return res