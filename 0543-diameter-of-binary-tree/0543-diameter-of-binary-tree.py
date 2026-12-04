class Solution(object):
    def diameterOfBinaryTree(self, root):
        ans = [0]

        def height(root):
            if root is None:
                return 0

            left = height(root.left)
            right = height(root.right)

            ans[0] = max(ans[0], left + right)

            return 1 + max(left, right)

        height(root)
        return ans[0]