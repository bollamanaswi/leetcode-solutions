class Solution(object):
    def minDiffInBST(self, root):
        l = []

        def inorder(root):
            if root is None:
                return

            inorder(root.left)
            l.append(root.val)
            inorder(root.right)

        inorder(root)

        ans = float('inf')

        for i in range(1, len(l)):
            ans = min(ans, l[i] - l[i-1])

        return ans
        