class Solution(object):
    def isValidBST(self, root):
        l = []

        def inorder(root):
            if root is None:
                return

            inorder(root.left)
            l.append(root.val)
            inorder(root.right)

        inorder(root)

        for i in range(1, len(l)):
            if l[i] <= l[i-1]:
                return False

        return True
        