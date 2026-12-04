class Solution(object):
    def kthSmallest(self, root, k):
        l = []

        def inorder(root):
            if root is None:
                return

            inorder(root.left)
            l.append(root.val)
            inorder(root.right)

        inorder(root)

        return l[k - 1]